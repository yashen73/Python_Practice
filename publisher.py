import paho.mqtt.client as mqtt
import time
import json
from datetime import datetime

BROKER = "localhost"        # or IP of your MQTT broker
PORT = 1883
TOPIC = "raspberrypi/sensors/temperature"
CLIENT_ID = "pi-publisher-01"

def read_cpu_temp():
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            return float(f.read()) / 1000.0
    except FileNotFoundError:
        return None

def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.publish("raspberrypi/status", "online", retain=True)

client = mqtt.Client(client_id=CLIENT_ID)
client.on_connect = on_connect
client.connect(BROKER, PORT, keepalive=60)
client.loop_start()

try:
    while True:
        temp = read_cpu_temp()
        payload = json.dumps({
            "device": CLIENT_ID,
            "temperature_c": temp,
            "timestamp": datetime.utcnow().isoformat()
        })
        result = client.publish(TOPIC, payload, qos=1)
        print(f"Published: {payload}  (rc={result.rc})")
        time.sleep(5)
except KeyboardInterrupt:
    print("Stopping...")
finally:
    client.publish("raspberrypi/status", "offline", retain=True)
    client.loop_stop()
    client.disconnect()