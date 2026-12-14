
import meshtastic.serial_interface
from pubsub import pub
import json
import time
from datetime import datetime

connected = False

def on_receive(packet, interface):
    print("\n" + "=" * 50)
    print("Time:", datetime.now().isoformat())
    print("From:", packet.get("fromId"))
    print("To:", packet.get("toId"))
    print("RSSI:", packet.get("rxRssi"))
    print("SNR:", packet.get("rxSnr"))

    decoded = packet.get("decoded", {})

    if "text" in decoded:
        print("Message:", decoded["text"])

    print(json.dumps(
        packet,
        indent=2,
        ensure_ascii=False,
        default=str
    ))

def on_connection(interface, topic=pub.AUTO_TOPIC):
    global connected
    connected = True
    print("Meshtastic connected!")

def on_disconnect(interface):
    global connected
    connected = False
    print("Meshtastic disconnected!")

pub.subscribe(on_receive, "meshtastic.receive")
pub.subscribe(on_connection, "meshtastic.connection.established")
pub.subscribe(on_disconnect, "meshtastic.connection.lost")

try:
    while True:
        interface = None

        try:
            print("Searching for Meshtastic...")
            interface = meshtastic.serial_interface.SerialInterface()
            connected = True

            print("Device found:", interface.devPath)

            while connected:
                time.sleep(1)

        except Exception as e:
            print("Error:", e)

        finally:
            connected = False
            if interface:
                try:
                    interface.close()
                except Exception:
                    pass

        print("Retrying in 3 seconds...")
        time.sleep(3)

except KeyboardInterrupt:
    print("Stopped.")
