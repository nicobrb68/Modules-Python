

class GardenError(Exception):
    pass


class WaterError(GardenError):
    pass


class GardenManager:
    def __init__(self) -> None:
        self.plants = {}

    class WateringTank:
        def __init__(self, water=2) -> None:
            self.watertank = water

    def add_plant(self, plant_name: str) -> None:
        if not plant_name:
            intro: str = "Error adding plant: "
            raise ValueError(f"{intro}Plant name cannot be empty!")
        self.plants[plant_name] = {"water": 0, "sun": 8}
        print(f"Added {plant_name} successfully")

    def water_plants(self, water_tank: WateringTank) -> None:
        print("Opening watering system")
        try:
            for name in self.plants:
                if water_tank.watertank <= 0:
                    intro: str = "Error watering plant: "
                    raise WaterError(f"{intro}Water tank is empty !")

                increment: int = 10 if name == "lettuce" else 0
                water_tank.watertank -= 1
                self.plants[name]["water"] += (5 + increment)
                print(f"Watering {name} - success")
        finally:
            print("Closing watering system (cleanup)")

    def check_health(self, plant_name) -> None:
        stats = self.plants[plant_name]
        if stats["water"] > 10:
            maxi: str = " is too high (max 10)"
            raise GardenError(f"Water level {stats['water']}{maxi}")
        if stats["water"] < 1:
            mini: str = " is too low (min 1)"
            raise GardenError(f"Water level {stats['water']}{mini}")
        h: str = ": healthy (water: "
        print(f"{plant_name}{h}{stats['water']}, sun: {stats['sun']})")


def test_garden_management() -> None:

    print("=== Garden Management System ===")

    garden: GardenManager = GardenManager()

    print("\nAdding plants to garden...")
    try:
        garden.add_plant("tomato")
        garden.add_plant("lettuce")
        garden.add_plant(None)
    except ValueError as e:
        print(e)

    water_tank = GardenManager.WateringTank()
    print("\nWatering plants...")
    try:
        garden.water_plants(water_tank)
    except WaterError as e:
        print(e)

    print("\nChecking plant health...")
    for name in garden.plants:
        try:
            garden.check_health(name)
        except GardenError as e:
            print(f"Error checking {name}: {e}")

    print("\nTesting error recovery...")
    try:
        if water_tank.watertank == 0:
            raise GardenError("Not enough water in tank")
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print("System recovered and continuing...")
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
