import paho.mqtt.client as mqtt
import json
from configs.settings import settings
from ingestion.parser import parse
from ingestion.validator import validate
from ingestion.database_writer import DatabaseWriter

class MQTTSubscriber:

    def __init__(self):
        self.writer = DatabaseWriter()
        self.client = mqtt.Client()

        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message

    def on_connect(self, client, userdata, flags, rc):

        print("Connected.")

        client.subscribe("building/#")

    def on_message(self, client, userdata, msg):
        payload = json.loads(msg.payload.decode())

        message = parse(payload)

        if not validate(message):
            return

        self.writer.write(message)

        print(message)

    def run(self):

        self.client.connect(
            settings.MQTT_HOST,
            settings.MQTT_PORT
        )

        self.client.loop_forever()