from dataclasses import dataclass


@dataclass
class Sensor:

    sensor_id: int

    room_id: str

    sensor_type: str

    unit: str