from simulator.building import Building
from simulator.room import Room
from simulator.sensor import Sensor

from simulator.constants import (
    TEMPERATURE,
    HUMIDITY,
    OCCUPANCY,
    CO2,
    ENERGY
)


def create_building():

    sensor_id = 1

    rooms_data = [

    (
        "master-bedroom",
        "Master Bedroom",
        "bedroom",
        [TEMPERATURE, HUMIDITY, OCCUPANCY]
    ),

    (
        "bedroom-2",
        "Bedroom 2",
        "bedroom",
        [TEMPERATURE, HUMIDITY, OCCUPANCY]
    ),

    (
        "living-room",
        "Living Room",
        "living",
        [TEMPERATURE, HUMIDITY, OCCUPANCY, CO2, ENERGY]
    ),

    (
        "kitchen",
        "Kitchen",
        "kitchen",
        [TEMPERATURE, HUMIDITY, ENERGY]
    ),

    (
        "bathroom-1",
        "Bathroom 1",
        "bathroom",
        [HUMIDITY, OCCUPANCY]
    ),

    (
        "bathroom-2",
        "Bathroom 2",
        "bathroom",
        [HUMIDITY, OCCUPANCY]
    ),

    (
        "hallway",
        "Hallway",
        "hallway",
        [TEMPERATURE, OCCUPANCY]
    ),

    (
        "balcony",
        "Balcony",
        "balcony",
        [TEMPERATURE, HUMIDITY]
    )

]

    rooms = []

    for room_id, room_name, room_type, sensor_types in rooms_data:

        sensors = []

        for sensor_type in sensor_types:

            unit = {
                TEMPERATURE: "°C",
                HUMIDITY: "%",
                OCCUPANCY: "bool",
                CO2: "ppm",
                ENERGY: "W"
            }[sensor_type]

            sensors.append(
                Sensor(
                    sensor_id=sensor_id,
                    room_id=room_id,
                    sensor_type=sensor_type,
                    unit=unit
                )
            )

            sensor_id += 1

        rooms.append(
            Room(
                room_id=room_id,
                room_name=room_name,
                room_type=room_type,
                sensors=sensors
            )
        )

    return Building(
        name="105 sqm Apartment",
        rooms=rooms
    )