from ingestion.parser import SensorMessage


def validate(message: SensorMessage) -> bool:

    if message.sensor_id <= 0:
        return False

    if message.room_id == "":
        return False

    if message.sensor_type == "":
        return False

    if message.unit == "":
        return False

    return True