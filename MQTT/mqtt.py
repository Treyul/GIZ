import paho.mqtt.client as paho
from paho import mqtt
import json
from utils.models import Environment_logs, Power_logs
from django.conf import settings

MQTT_SERVER = 'a3d242a271f04d2eb18abaf4d08d4dc1.s1.eu.hivemq.cloud'
MQTT_PORT = 8883
MQTT_KEEPALIVE = 60
MQTT_USER = 'Emmanuel'
MQTT_PASSWORD = 'GIZtesting1'

def on_connect(mqtt_client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected successfully")
        mqtt_client.subscribe("django/mqtt")
        mqtt_client.subscribe("DClogger/environment")
        mqtt_client.subscribe("DClogger/parameters")
        mqtt_client.subscribe("DClogger/token")
        
    else:
        print("Bad connection. Code:", reason_code)


def on_message(mqtt_client, userdata, msg):
    
    # publish data to database logs
    if msg.topic == "DClogger/environment":
        data = json.loads(msg.payload)
        
        print(data)
    elif msg.topic == "DClogger/parameters":
        data = json.loads(msg.payload)
        print(data)
    elif msg.topic == "DClogger/token":
        data = json.loads(msg.payload)
        print(data)
        
    else:
        print("Wrong message")
    print(f"Received message on topic: {msg.topic} with payload: {msg.payload}")


def create_mqtt_client():
    """Create and return an MQTT client configured for connection"""
    # client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    client = paho.Client(client_id="", userdata=None, protocol=paho.MQTTv5)
    client.on_connect = on_connect
    client.on_message = on_message
    
    client.tls_set(tls_version=mqtt.client.ssl.PROTOCOL_TLS)

    # Only set credentials if they are provided
    if MQTT_USER and MQTT_PASSWORD:
        client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    
    client.connect(
        host=MQTT_SERVER,
        port=MQTT_PORT,
        keepalive=MQTT_KEEPALIVE
    )
    
    return client

