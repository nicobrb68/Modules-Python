

def water_plants(plant_list) -> None:

    print("Opening watering system")
    success: bool = True
    try:
        for item in plant_list:
            print("Watering " + item)
    except TypeError:
        print(f"Error: Cannot water {item} - invalid plant!")
        success = False
    finally:
        print("Closing watering system (cleanup)")
    if success:
        print("Watering completed successfully!")


def test_watering_system() -> None:

    print("=== Garden Watering System ===")

    print("\nTesting normal watering...")
    plant_list = ["tomato", "lettuce", "carrots"]
    water_plants(plant_list)

    print("\nTesting with error...")
    plant_list = ["tomato", None, "lettuce", "carrots"]
    water_plants(plant_list)

    print("\nCleanup always happens, even with errors!")


def main() -> None:
    test_watering_system()


if __name__ == "__main__":
    main()
