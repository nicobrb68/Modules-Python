

def check_plant_health(plant_name, water_level, sunlight_hours: int) -> None:

    if not plant_name:
        raise ValueError("Error: Plant name cannot be empty!")

    water_reasonable: bool = (1 <= water_level <= 10)
    if not water_reasonable:
        intro: str = "Error: Water level "
        if water_level > 10:
            raise ValueError(f"{intro}{water_level} is too high (max 10)")
        else:
            raise ValueError(f"{intro}{water_level} is too low (min 1)")
    correct_sunlight: bool = (2 <= sunlight_hours <= 12)
    if not correct_sunlight:
        intro = "Error: Sunlight hours "
        if sunlight_hours < 2:
            raise ValueError(f"{intro}{sunlight_hours} is too low (min 2)")
        else:
            raise ValueError(f"{intro}{sunlight_hours} is too high (max 12)")

    print(f"Plant '{plant_name}' is healthy!")


def test_plant_checks() -> None:

    print("==== Garden Plant Health Checker ===")
    plant_name: str = "tomato"
    water_level: int = 9
    sunlight_hours: int = 3

    print("\nTesting good values...")
    try:
        check_plant_health(plant_name, water_level, sunlight_hours)
    except ValueError as e:
        print(e)

    print("\nTesting empty plant name...")
    plant_name = None
    try:
        check_plant_health(plant_name, water_level, sunlight_hours)
    except ValueError as e:
        print(e)
    plant_name = "tomato"

    print("\nTesting bad water level...")
    water_level = 15
    try:
        check_plant_health(plant_name, water_level, sunlight_hours)
    except ValueError as e:
        print(e)
    water_level = 5

    print("\nTesting bad sunlight hours...")
    sunlight_hours = 0
    try:
        check_plant_health(plant_name, water_level, sunlight_hours)
    except ValueError as e:
        print(e)

    print("\nAll error raising tests completed!")


def main() -> None:
    test_plant_checks()


if __name__ == "__main__":
    main()
