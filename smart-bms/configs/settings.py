
from pathlib import Path

from dotenv import load_dotenv

import os

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


class Settings:

    PROJECT_NAME = "Smart BMS"

    PROJECT_VERSION = "1.0.0"

    POSTGRES_DB = os.getenv("POSTGRES_DB")

    POSTGRES_USER = os.getenv("POSTGRES_USER")

    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

    DB_HOST = os.getenv("DB_HOST", "localhost")

    DB_PORT = int(os.getenv("DB_PORT", 5432))

    MQTT_HOST = os.getenv("MQTT_HOST", "localhost")

    MQTT_PORT = int(os.getenv("MQTT_PORT", 1883))

    API_PORT = int(os.getenv("API_PORT", 8000))

    STREAMLIT_PORT = int(os.getenv("STREAMLIT_PORT", 8501))


settings = Settings()