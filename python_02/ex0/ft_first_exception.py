

def check_temperature(temp_str: str) -> int | None:

    try:
        temp: int = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return None

    if temp >= 0 and temp <= 40:
        print(f"Temperature {temp}°C is perfect for plants!")
    elif temp > 40:
        print(f"Error: {temp}°C is too hot for plants (max 40°C)")
    elif temp < 0:
        print(f"Error: {temp}°C is too cold for plants (min 0°C)")

    return temp


def test_temperature_input() -> None:

    print("=== Garden Temperature Checker ===")

    temp: str = input("\nTesting temperature: ")
    check_temperature(temp)

    temp: str = input("\nTesting temperature: ")
    check_temperature(temp)

    temp = input("\nTesting temperature: ")
    check_temperature(temp)

    temp = input("\nTesting temperature: ")
    check_temperature(temp)

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
