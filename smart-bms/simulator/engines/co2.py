import random

from simulator.environment import Environment


class CO2Engine:

    def generate(
        self,
        room_type: str,
        environment: Environment,
        occupied: int
    ):

        base = 420

        room_offset = {
            "living": 30,
            "bedroom": 20,
            "kitchen": 40,
            "bathroom": 15,
            "hallway": 10,
            "balcony": -30
        }

        value = base + room_offset.get(room_type, 0)

        if occupied:
            value += random.randint(250, 600)

        value += random.gauss(0, 10)

        value = max(350, value)

        return round(value, 2)