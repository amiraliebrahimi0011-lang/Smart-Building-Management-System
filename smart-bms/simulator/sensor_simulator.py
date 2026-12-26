from simulator.factory import create_building

from simulator.environment import Environment
from simulator.reading import Reading

from simulator.engines.temperature import TemperatureEngine
from simulator.engines.humidity import HumidityEngine
from simulator.engines.occupancy import OccupancyEngine
from simulator.engines.co2 import CO2Engine
from simulator.engines.energy import EnergyEngine


class SensorSimulator:

    def __init__(self):

        self.building = create_building()

        self.temperature = TemperatureEngine()
        self.humidity = HumidityEngine()
        self.occupancy = OccupancyEngine()
        self.co2 = CO2Engine()
        self.energy = EnergyEngine()

    def generate(self, environment: Environment):

        readings = []

        for room in self.building.rooms:

            occupied = self.occupancy.generate(
                room.room_type,
                environment
            )

            for sensor in room.sensors:

                if sensor.sensor_type == "temperature":

                    value = self.temperature.generate(
                        room.room_type,
                        environment
                    )

                elif sensor.sensor_type == "humidity":

                    value = self.humidity.generate(
                        room.room_type,
                        environment
                    )

                elif sensor.sensor_type == "occupancy":

                    value = occupied

                elif sensor.sensor_type == "co2":

                    value = self.co2.generate(
                        room.room_type,
                        environment,
                        occupied
                    )

                elif sensor.sensor_type == "energy":

                    value = self.energy.generate(
                        room.room_type,
                        environment,
                        occupied
                    )

                else:
                    continue

                readings.append(

                    Reading(

                        sensor_id=sensor.sensor_id,

                        room_id=sensor.room_id,

                        sensor_type=sensor.sensor_type,

                        unit=sensor.unit,

                        value=value,

                        timestamp=environment.current_time

                    )

                )

        return readings