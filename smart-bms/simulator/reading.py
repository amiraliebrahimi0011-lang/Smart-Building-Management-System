from dataclasses import dataclass
from datetime import datetime


@dataclass
class Reading:

    sensor_id: int

    room_id: str

    sensor_type: str

    unit: str

    value: float | int

    timestamp: datetime