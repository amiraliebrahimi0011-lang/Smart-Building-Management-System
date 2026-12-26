from datetime import datetime

from simulator.environment import Environment
from simulator.engines.energy import EnergyEngine
from simulator.engines.occupancy import OccupancyEngine

env = Environment(
    current_time=datetime.now(),
    outdoor_temperature=32,
    season="summer",
    weather="sunny"
)

occupancy_engine = OccupancyEngine()
energy_engine = EnergyEngine()

rooms = [
    "bedroom",
    "living",
    "kitchen",
    "bathroom",
    "hallway",
    "balcony"
]

for room in rooms:

    occupied = occupancy_engine.generate(room, env)

    energy = energy_engine.generate(
        room,
        env,
        occupied
    )

    print(
        f"{room:10} | occupied={occupied} | {energy:.2f} W"
    )