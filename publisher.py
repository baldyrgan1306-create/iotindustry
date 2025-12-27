import paho.mqtt.client as mqtt
import random
import json
import time

client = mqtt.Client()
client.connect("localhost", 1883, 60)

while True:
    data = {
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(40, 70), 2)
    }
    client.publish("iot/sensor", json.dumps(data))
    print("Sent:", data)
    time.sleep(5)

