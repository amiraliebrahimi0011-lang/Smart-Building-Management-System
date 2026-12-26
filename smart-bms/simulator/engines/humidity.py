import math
import random

from simulator.environment import Environment


class HumidityEngine:

    def __init__(self):

        self.base_humidity = 50

    def generate(self, room_type: str, environment: Environment):

        hour = environment.hour()

        daily = math.cos((hour - 10) * math.pi / 12)

        humidity = self.base_humidity + daily * 5

        adjustments = {
            "bedroom": 0,
            "living": -2,
            "kitchen": 8,
            "bathroom": 15,
            "hallway": -1,
            "balcony": 5
        }

        humidity += adjustments.get(room_type, 0)

        humidity += random.gauss(0, 1)

        humidity = max(20, min(95, humidity))

        return round(humidity, 2)