import math
import random
from datetime import datetime


class TemperatureEngine:

    def __init__(self):

        self.base_temperature = 22.0

    def generate(self, room_type: str, environment):

        hour = environment.hour()

        # Daily cycle
        daily = math.sin((hour - 8) * math.pi / 12)

        value = self.base_temperature + daily * 2

        # Room adjustments
        adjustments = {
            "bedroom": -0.5,
            "living": 0.5,
            "kitchen": 1.5,
            "bathroom": 1.0,
            "hallway": 0.0,
            "balcony": -2.0
        }

        value += adjustments.get(room_type, 0)

        # Random sensor noise
        value += random.gauss(0, 0.25)

        return round(value, 2)