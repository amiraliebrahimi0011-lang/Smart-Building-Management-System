from datetime import datetime

from simulator.environment import Environment
from simulator.sensor_simulator import SensorSimulator

env = Environment(
    current_time=datetime.now(),
    outdoor_temperature=35,
    season="summer",
    weather="sunny"
)

simulator = SensorSimulator()

readings = simulator.generate(env)

for r in readings:

    print(
        f"{r.sensor_id:02d} | "
        f"{r.room_id:18} | "
        f"{r.sensor_type:12} | "
        f"{r.value}"
    )