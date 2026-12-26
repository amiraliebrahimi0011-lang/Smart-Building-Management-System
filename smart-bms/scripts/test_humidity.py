from datetime import datetime

from simulator.environment import Environment
from simulator.engines.humidity import HumidityEngine

env = Environment(
    current_time=datetime.now(),
    outdoor_temperature=34,
    season="summer",
    weather="sunny"
)

engine = HumidityEngine()

rooms = [
    "bedroom",
    "living",
    "kitchen",
    "bathroom",
    "hallway",
    "balcony"
]

for room in rooms:

    value = engine.generate(room, env)

    print(f"{room:10} : {value} %")