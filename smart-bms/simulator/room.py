from dataclasses import dataclass

from simulator.sensor import Sensor


@dataclass
class Room:

    room_id: str

    room_name: str

    room_type: str

    sensors: list[Sensor]