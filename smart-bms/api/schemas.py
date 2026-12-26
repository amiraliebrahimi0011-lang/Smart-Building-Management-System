from datetime import datetime

from pydantic import BaseModel


class ReadingResponse(BaseModel):
    sensor_id: int
    value: float
    time: datetime

    class Config:
        from_attributes = True