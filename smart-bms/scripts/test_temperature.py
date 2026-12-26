from simulator.engines.temperature import TemperatureEngine

engine = TemperatureEngine()

room_types = [
    "bedroom",
    "living",
    "kitchen",
    "bathroom",
    "hallway",
    "balcony"
]

for room in room_types:

    value = engine.generate(room)

    print(f"{room:10} : {value} °C")