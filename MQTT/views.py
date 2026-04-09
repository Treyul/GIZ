import json
import paho.mqtt.client as paho
from paho import mqtt

from django.http import JsonResponse
from django.conf import settings

MQTT_SERVER = 'a3d242a271f04d2eb18abaf4d08d4dc1.s1.eu.hivemq.cloud'
MQTT_PORT = 8883
MQTT_KEEPALIVE = 60
MQTT_USER = 'Emmanuel'
MQTT_PASSWORD = 'GIZtesting1'

def publish_message(request):
    request_data = json.loads(request.body)
    print(request_data)
    # Create a temporary client for publishing
    client = paho.Client(client_id="", userdata=None, protocol=paho.MQTTv5)
    
    client.tls_set(tls_version=mqtt.client.ssl.PROTOCOL_TLS)
    # Only set credentials if they are provided
    if MQTT_USER and MQTT_PASSWORD:
        client.username_pw_set(MQTT_USER, MQTT_PASSWORD)
    
    client.connect(
        host=MQTT_SERVER,
        port=MQTT_PORT,
        keepalive=MQTT_KEEPALIVE
    )
    
    rc, mid = client.publish(request_data["topic"], payload=request_data["msg"],qos=1)
    client.disconnect()
    
    return JsonResponse({"code": rc})

