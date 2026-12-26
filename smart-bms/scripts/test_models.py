from simulator.sensor import Sensor
from simulator.room import Room
from simulator.building import Building

temperature = Sensor(
    sensor_id=1,
    room_id="living-room",
    sensor_type="temperature",
    unit="°C"
)

living = Room(
    room_id="living-room",
    room_name="Living Room",
    sensors=[temperature]
)

building = Building(
    name="Smart Apartment",
    rooms=[living]
)

print(building)