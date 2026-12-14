
import meshtastic.serial_interface
from pubsub import pub
import requests
import time
import threading
import queue
import re

# ==============================
# CONFIGURATION
# ==============================

API_URL = "https://vrlin.co/ai/api/bggpt/proxy.php"
MODEL = "bggpt-gemma-3-27b-fp8"

MAX_BYTES = 180
MAX_TOKENS = 150
PACKET_DELAY = 5
RETRY_DELAY = 3

jobs = queue.Queue(maxsize=20)
connected = False

# ==============================
# TRANSLITERATION
# ==============================

mapping = {
    "а": "a", "б": "b", "в": "v",
    "г": "g", "д": "d", "е": "e",
    "ж": "zh", "з": "z", "и": "i",
    "й": "y", "к": "k", "л": "l",
    "м": "m", "н": "n", "о": "o",
    "п": "p", "р": "r", "с": "s",
    "т": "t", "у": "u", "ф": "f",
    "х": "h", "ц": "ts", "ч": "ch",
    "ш": "sh", "щ": "sht", "ъ": "a",
    "ь": "y", "ю": "yu", "я": "ya"
}

mapping.update({
    k.upper(): v.capitalize()
    for k, v in mapping.items()
})


def transliterate(text):
    text = re.sub(r"\*\*|__|`|###|##", "", text)

    text = text.replace("–", "-")
    text = text.replace("—", "-")
    text = text.replace("„", '"')
    text = text.replace("“", '"')
    text = text.replace("”", '"')
    text = text.replace("…", "...")

    text = "".join(
        mapping.get(c, c)
        for c in text
    )

    return text.encode(
        "ascii",
        errors="ignore"
    ).decode("ascii").strip()


# ==============================
# VRLIN AI API
# ==============================

def ask_ai(message):
    response = requests.post(
        API_URL,
        headers={
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Ти си BulgarianGPT, достъпен "
                        "през Meshtastic LoRa мрежа. "
                        "Разбирай български на кирилица "
                        "и латиница. "
                        "Отговаряй винаги на български. "
                        "Бъди максимално кратък и точен. "
                        "Използвай максимум 200 символа. "
                        "Не използвай Markdown или емоджита."
                    )
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            "stream": False,
            "max_tokens": MAX_TOKENS
        },
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    answer = data["choices"][0]["message"]["content"]

    if not answer:
        raise ValueError("Empty AI response")

    return answer.strip()


# ==============================
# SPLIT LORA MESSAGES
# ==============================

def split_message(text):
    chunks = []

    # Reserve space for packet numbering
    limit = MAX_BYTES - 16

    while text:
        if len(text.encode("utf-8")) <= limit:
            chunks.append(text)
            break

        end = limit

        while len(text[:end].encode("utf-8")) > limit:
            end -= 1

        # Prefer splitting between words
        space = text.rfind(" ", 0, end)

        if space > 0:
            end = space

        chunks.append(text[:end].strip())
        text = text[end:].strip()

    return chunks


# ==============================
# SEND MESSAGE
# ==============================

def send_reply(interface, sender, text):
    text = transliterate(text)

    if not text:
        text = "Nyama otgovor."

    chunks = split_message(text)

    for i, chunk in enumerate(chunks):

        if not connected:
            raise ConnectionError(
                "Meshtastic disconnected"
            )

        if len(chunks) > 1:
            chunk = f"[{i+1}/{len(chunks)}] {chunk}"

        interface.sendText(
            chunk,
            destinationId=sender,
            wantAck=True
        )

        print(f"[TX] To: {sender}")
        print(f"[TX] Message: {chunk}")
        print(f"[TX] Bytes: {len(chunk.encode('utf-8'))}")

        if i < len(chunks) - 1:
            time.sleep(PACKET_DELAY)


# ==============================
# AI BACKGROUND WORKER
# ==============================

def worker():
    while True:
        interface, sender, message = jobs.get()

        try:
            if not connected:
                continue

            start = time.monotonic()

            print(f"[AI REQUEST] {message}")

            answer = ask_ai(message)

            elapsed = time.monotonic() - start

            print(f"[AI RESPONSE] {answer}")
            print(f"[AI TIME] {elapsed:.2f} seconds")

            send_reply(
                interface,
                sender,
                answer
            )

        except Exception as e:
            print(f"[ERROR] {e}")

            try:
                send_reply(
                    interface,
                    sender,
                    "AI услугата временно е недостъпна."
                )
            except Exception as send_error:
                print(f"[TX ERROR] {send_error}")

        finally:
            jobs.task_done()


# ==============================
# RECEIVE MESHTASTIC PACKETS
# ==============================

def on_receive(packet, interface):
    decoded = packet.get("decoded", {})

    portnum = decoded.get("portnum")

    if portnum == "ROUTING_APP":
        routing = decoded.get("routing", {})

        print(
            f"[ROUTING] From: {packet.get('fromId')} "
            f"Request: {decoded.get('requestId')} "
            f"Status: {routing.get('errorReason')}"
        )

        return

    if portnum != "TEXT_MESSAGE_APP":
        return

    sender = packet.get("fromId")
    destination = packet.get("to")
    message = decoded.get("text", "").strip()

    if not sender or not message:
        return

    if not interface.myInfo:
        return

    my_node = interface.myInfo.my_node_num

    # Ignore own messages
    if packet.get("from") == my_node:
        return

    # Accept direct messages only
    if destination != my_node:
        return

    print("\n" + "=" * 50)
    print(f"[RX] From: {sender}")
    print(f"[RX] Message: {message}")
    print(f"[RX] RSSI: {packet.get('rxRssi')}")
    print(f"[RX] SNR: {packet.get('rxSnr')}")

    try:
        jobs.put_nowait(
            (interface, sender, message)
        )

        print(f"[QUEUE] Pending: {jobs.qsize()}")

    except queue.Full:
        print("[ERROR] Request queue is full")


# ==============================
# CONNECTION EVENTS
# ==============================

def on_connection(interface, topic=pub.AUTO_TOPIC):
    global connected

    connected = True

    print("[SYSTEM] Meshtastic connected")


def on_disconnect(interface):
    global connected

    connected = False

    print("[SYSTEM] Meshtastic disconnected")


# ==============================
# SUBSCRIPTIONS
# ==============================

pub.subscribe(
    on_receive,
    "meshtastic.receive"
)

pub.subscribe(
    on_connection,
    "meshtastic.connection.established"
)

pub.subscribe(
    on_disconnect,
    "meshtastic.connection.lost"
)


# ==============================
# START WORKER
# ==============================

threading.Thread(
    target=worker,
    daemon=True
).start()


# ==============================
# AUTO CONNECT / RECONNECT
# ==============================

try:
    while True:
        interface = None

        try:
            print("[SYSTEM] Searching for Meshtastic...")

            interface = (
                meshtastic.serial_interface.SerialInterface()
            )

            connected = True

            print("\n" + "=" * 50)
            print("VRLIN AI MESH GATEWAY ONLINE")
            print("=" * 50)

            print(
                "Port:",
                getattr(interface, "devPath", "AUTO")
            )

            print(
                "Node:",
                f"!{interface.myInfo.my_node_num:08x}"
            )

            print("API:", API_URL)
            print("Model:", MODEL)
            print("Transliteration: ENABLED")
            print("Mode: DIRECT MESSAGES ONLY")
            print("=" * 50)

            while connected:
                time.sleep(1)

        except Exception as e:
            print(f"[CONNECTION ERROR] {e}")

        finally:
            connected = False

            if interface:
                try:
                    interface.close()
                except Exception:
                    pass

        print(
            f"[SYSTEM] Reconnecting in {RETRY_DELAY}s..."
        )

        time.sleep(RETRY_DELAY)

except KeyboardInterrupt:
    print("\n[SYSTEM] Gateway stopped.")
