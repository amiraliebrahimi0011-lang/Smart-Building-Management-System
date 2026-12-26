from datetime import datetime

from simulator.environment import Environment
from simulator.engines.temperature import TemperatureEngine

env = Environment(
    current_time=datetime.now(),
    outdoor_temperature=34,
    season="summer",
    weather="sunny"
)

engine = TemperatureEngine()

print(engine.generate("living", env))