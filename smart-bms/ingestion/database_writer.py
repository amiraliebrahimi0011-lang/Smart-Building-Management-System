from sqlalchemy.orm import Session

from database.connection import engine

from database.crud import ReadingCRUD


class DatabaseWriter:

    def write(self, message):

        session = Session(engine)

        ReadingCRUD.insert(

            session=session,

            sensor_id=message.sensor_id,

            timestamp=message.timestamp,

            value=message.value

        )

        session.close()