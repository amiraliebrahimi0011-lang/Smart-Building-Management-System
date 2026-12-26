from datetime import datetime

from simulator.environment import Environment
from simulator.engines.co2 import CO2Engine
from simulator.engines.occupancy import OccupancyEngine

env = Environment(
    current_time=datetime.now(),
    outdoor_temperature=32,
    season="summer",
    weather="sunny"
)

occupancy_engine = OccupancyEngine()
co2_engine = CO2Engine()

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

    co2 = co2_engine.generate(
        room,
        env,
        occupied
    )

    print(
        f"{room:10} | occupied={occupied} | CO2={co2} ppm"
    )