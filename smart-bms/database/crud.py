from sqlalchemy.orm import Session
from sqlalchemy import select
from database.tables import Reading


class ReadingCRUD:

    @staticmethod

    def latest(session: Session, limit: int = 50):

        stmt = (
            select(Reading)
            .order_by(Reading.time.desc())
            .limit(limit)
        )

        return session.execute(stmt).scalars().all()
    
    def insert(
        session: Session,
        sensor_id: int,
        timestamp,
        value: float
    ):

        reading = Reading(

            sensor_id=sensor_id,

            time=timestamp,

            value=value
        )

        session.add(reading)

        session.commit()

from database.tables import Room, Sensor

class RoomCRUD:

    @staticmethod
    def get_all(session: Session):
        return session.query(Room).all()


class SensorCRUD:

    @staticmethod
    def get_all(session: Session):
        return session.query(Sensor).all()