from sqlalchemy import (
    Column,
    Integer,
    Float,
    DateTime,
    ForeignKey,
    String
)

from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Reading(Base):

    __tablename__ = "readings"

    time = Column(
        DateTime(timezone=True),
        primary_key=True
    )

    sensor_id = Column(
        Integer,
        ForeignKey("sensors.sensor_id"),
        primary_key=True
    )

    value = Column(
        Float,
        nullable=False
    )

class Room(Base):
    __tablename__ = "rooms"

    room_id = Column(String(30), primary_key=True)
    room_name_fa = Column(String(60))
    room_type = Column(String(30))
    area_sqm = Column(Float)
class Sensor(Base):
    __tablename__ = "sensors"

    sensor_id = Column(Integer, primary_key=True)

    room_id = Column(
        String(30),
        ForeignKey("rooms.room_id")
    )

    sensor_type = Column(String(30))
    mqtt_topic = Column(String(100))
    unit = Column(String(20))
    mqtt_topic = Column(String(100))
    created_at = Column(DateTime(timezone=True))