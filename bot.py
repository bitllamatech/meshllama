
import meshtastic.serial_interface
from pubsub import pub
import time

def on_receive(packet, interface):
    decoded = packet.get("decoded", {})

    if decoded.get("portnum") != "TEXT_MESSAGE_APP":
        return

    sender = packet.get("fromId")
    message = decoded.get("text", "")

    if not sender or packet.get("from") == interface.myInfo.my_node_num:
        return

    print(f"[{sender}] {message}")

    if message.lower().strip() == "hi":
        response = "Hello from Python!"

    elif message.lower().strip() == "ping":
        response = "PONG"

    elif message.lower().strip() == "status":
        response = "Gateway ONLINE"

    else:
        return

    interface.sendText(
        response,
        destinationId=sender,
        wantAck=True
    )

    print(f"[REPLY] {response}")

pub.subscribe(on_receive, "meshtastic.receive")

interface = meshtastic.serial_interface.SerialInterface()

print("Meshtastic Gateway ONLINE")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    interface.close()
