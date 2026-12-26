import json

import paho.mqtt.client as mqtt

from configs.settings import settings

from simulator.reading import Reading


class MQTTPublisher:

    def __init__(self):

        self.client = mqtt.Client()

        self.client.connect(

            settings.MQTT_HOST,

            settings.MQTT_PORT

        )

    def publish(self, reading: Reading):

        topic = f"building/{reading.room_id}/{reading.sensor_type}"

        payload = {

            "sensor_id": reading.sensor_id,

            "room_id": reading.room_id,

            "sensor_type": reading.sensor_type,

            "value": reading.value,

            "unit": reading.unit,

            "timestamp": reading.timestamp.isoformat()

        }

        self.client.publish(

            topic,

            json.dumps(payload)

        )

        print(

            f"Published -> {topic}"

        )