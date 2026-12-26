from dataclasses import dataclass

from datetime import datetime


@dataclass
class SensorMessage:

    sensor_id: int

    room_id: str

    sensor_type: str

    value: float

    unit: str

    timestamp: datetime


def parse(payload: dict):

    return SensorMessage(

        sensor_id=payload["sensor_id"],

        room_id=payload["room_id"],

        sensor_type=payload["sensor_type"],

        value=float(payload["value"]),

        unit=payload["unit"],

        timestamp=datetime.fromisoformat(
            payload["timestamp"]
        )

    )