from dataclasses import dataclass
from datetime import datetime


@dataclass
class Environment:

    current_time: datetime

    outdoor_temperature: float

    season: str

    weather: str

    def hour(self):

        return self.current_time.hour