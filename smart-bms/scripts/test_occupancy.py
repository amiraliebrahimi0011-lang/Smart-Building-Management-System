from datetime import datetime

from simulator.environment import Environment
from simulator.engines.occupancy import OccupancyEngine

env = Environment(
    current_time=datetime.now(),
    outdoor_temperature=32,
    season="summer",
    weather="sunny"
)

engine = OccupancyEngine()

rooms = [
    "bedroom",
    "living",
    "kitchen",
    "bathroom",
    "hallway",
    "balcony"
]

for room in rooms:

    print(
        f"{room:10} : {engine.generate(room, env)}"
    )