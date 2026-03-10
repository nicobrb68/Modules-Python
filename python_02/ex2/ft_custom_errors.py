

def ft_custom_errors() -> None:

    print("=== Custom Garden Errors Demo ===")

    class GardenError(Exception):
        pass

    class PlantError(GardenError):
        pass

    class WaterError(GardenError):
        pass

    class WaterTank():
        def __init__(self):
            self.tank: int = 0

        def fill_tank(self):
            self.tank += 100

    class Plant:

        def __init__(self, name: str) -> None:
            self.name: str = name
            self.wilting: bool = False

        def set_wilting_true(self) -> None:
            self.wilting = True

        def is_wilting(self) -> None:
            if self.wilting is True:
                raise PlantError(f"The {self.name} plant is wilting!")
            print(f"The {self.name} is fine!")

        def water_plant(self, water_tank) -> None:
            if water_tank.tank <= 0:
                raise WaterError("Not enough water in the tank!")
            water_tank.tank -= 1
            print("Plant watered successfully!")

    def call_water() -> None:
        return tomato.water_plant(tank)

    tank = WaterTank()
    tomato = Plant("tomato")

    tomato.set_wilting_true()

    print("\nTesting PlantError...")
    try:
        tomato.is_wilting()
    except PlantError as e:
        print(f"Caught a PlantError: {e}")

    print("\nTesting WaterError...")
    try:
        tomato.water_plant(tank)
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("\nTesting catching all garden errors...")
    actions = [tomato.is_wilting, call_water]
    for action in actions:
        try:
            action()
        except (GardenError) as e:
            print(f"Caught a garden error: {e}")

    print("\nAll custom error types work correctly!")


def main() -> None:
    ft_custom_errors()


if __name__ == "__main__":
    main()
