import paho.mqtt.client as mqtt
import json
import random
import time
from datetime import datetime

# MQTT settings
broker = "test.mosquitto.org"
port = 1883
topic = "iot/sensor/room1"

client = mqtt.Client(mqtt.Client)
client.connect(broker, port)

print("Publisher started...")

while True:
    data = {
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(40, 70), 2),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    payload = json.dumps(data)
    client.publish(topic, payload)
    print(f"Published: {payload}")
    time.sleep(5)  # publish every 5 seconds


import paho.mqtt.client as mqtt
import mysql.connector
import json

# MySQL settings
db = mysql.connector.connect(
    host="localhost",
    user="root",           # replace with your MySQL user
    password="YOUR_PASSWORD",  # replace with your MySQL password
    database="iot_dashboard"
)

cursor = db.cursor()
topic = "iot/sensor/room1"

def on_connect(client, userdata, flags, rc):
    print("Connected with result code "+str(rc))
    client.subscribe(topic)

def on_message(client, userdata, msg):
    data = json.loads(msg.payload)
    sql = "INSERT INTO sensor_data (temperature, humidity, timestamp) VALUES (%s, %s, %s)"
    val = (data["temperature"], data["humidity"], data["timestamp"])
    cursor.execute(sql, val)
    db.commit()
    print(f"Saved to DB: {data}")

client = mqtt.Client(mqtt.Client)
client.on_connect = on_connect
client.on_message = on_message

client.connect("test.mosquitto.org", 1883, 60)
print("Subscriber started...")
client.loop_forever()




CREATE DATABASE IF NOT EXISTS iot_dashboard;

USE iot_dashboard;

CREATE TABLE IF NOT EXISTS sensor_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    temperature FLOAT,
    humidity FLOAT,
    timestamp DATETIME
);


Instructions:

Run database.sql in MySQL to create DB and table.

Edit subscriber.py → replace YOUR_PASSWORD with your MySQL password.

Run subscriber.py first → then publisher.py.

Open Grafana → connect MySQL → create dashboard.
