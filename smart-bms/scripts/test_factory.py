from simulator.factory import create_building

building = create_building()

print(f"Building : {building.name}")
print()

for room in building.rooms:

    print(room.room_name)

    for sensor in room.sensors:

        print(
            f"   {sensor.sensor_id:02d} | "
            f"{sensor.sensor_type:12} | "
            f"{sensor.unit}"
        )

    print()