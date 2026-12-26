from dataclasses import dataclass

from simulator.room import Room


@dataclass
class Building:

    name: str

    rooms: list[Room]