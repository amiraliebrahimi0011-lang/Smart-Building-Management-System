from datetime import datetime

from simulator.environment import Environment
from simulator.sensor_simulator import SensorSimulator

from mqtt.publisher import MQTTPublisher


env = Environment(

    current_time=datetime.now(),

    outdoor_temperature=34,

    season="summer",

    weather="sunny"

)

publisher = MQTTPublisher()

simulator = SensorSimulator()

readings = simulator.generate(env)

for reading in readings:

    publisher.publish(reading)