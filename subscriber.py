import mysql.connector
import json
import paho.mqtt.client as mqtt
from datetime import datetime

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="turan558",  
    database="iot_dashboard"
)
c = conn.cursor()

def on_message(client, userdata, msg):
    d = json.loads(msg.payload)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO data (time, temperature, humidity) VALUES (%s, %s, %s)", 
              (timestamp, d["temperature"], d["humidity"]))
    conn.commit()
    print("Saved:", timestamp, d)

client = mqtt.Client()
client.connect("localhost", 1883)
client.subscribe("iot/sensor")
client.on_message = on_message
client.loop_forever()
