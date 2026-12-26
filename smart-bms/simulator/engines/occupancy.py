import random

from simulator.environment import Environment


class OccupancyEngine:

    def generate(self, room_type: str, environment: Environment):

        hour = environment.hour()

        probability = {

            "bedroom": 0.10,
            "living": 0.30,
            "kitchen": 0.05,
            "bathroom": 0.02,
            "hallway": 0.02,
            "balcony": 0.01

        }

        # شب
        if 22 <= hour or hour < 7:

            probability["bedroom"] = 0.95
            probability["living"] = 0.05
            probability["kitchen"] = 0.01
            probability["bathroom"] = 0.05
            probability["hallway"] = 0.02
            probability["balcony"] = 0.00

        # عصر
        elif 18 <= hour < 22:

            probability["living"] = 0.85
            probability["kitchen"] = 0.35
            probability["bedroom"] = 0.25

        # صبح
        elif 7 <= hour < 9:

            probability["kitchen"] = 0.80
            probability["bathroom"] = 0.60
            probability["hallway"] = 0.50

        occupied = random.random() < probability.get(room_type, 0)

        return int(occupied)