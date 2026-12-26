import random

from simulator.environment import Environment


class EnergyEngine:

    def generate(
        self,
        room_type: str,
        environment: Environment,
        occupied: int
    ):

        hour = environment.hour()

        base = {
            "living": 120,
            "bedroom": 40,
            "kitchen": 180,
            "bathroom": 20,
            "hallway": 15,
            "balcony": 5
        }

        value = base.get(room_type, 30)

        # مصرف پایه در طول روز
        if 7 <= hour <= 22:
            value *= 1.2
        else:
            value *= 0.7

        # حضور افراد
        if occupied:
            value *= random.uniform(1.4, 2.2)

        # نویز
        value += random.gauss(0, value * 0.05)

        return round(max(value, 0), 2)