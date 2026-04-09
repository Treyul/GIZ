from django.apps import AppConfig

class MqttConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'MQTT'

    def ready(self):
        from . import mqtt
        # import MQTT.mqtt  # import here, NOT in __init__.py
        client = mqtt.create_mqtt_client()
        client.loop_start()