from fastapi import APIRouter
from sqlalchemy.orm import Session
from database.connection import engine
from database.crud import ReadingCRUD
from database.crud import RoomCRUD, SensorCRUD

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/readings/latest")
def latest():

    session = Session(engine)

    data = ReadingCRUD.latest(session)

    session.close()

    return data

@router.get("/rooms")
def rooms():

    session = Session(engine)

    data = RoomCRUD.get_all(session)

    session.close()

    return data


@router.get("/sensors")
def sensors():

    session = Session(engine)

    data = SensorCRUD.get_all(session)

    session.close()

    return data