def garden_operations() -> None:
    int("abc")
    10 / 0
    open("missing.txt")
    garden = {"rose": "red"}
    garden["missing_plant"]


def test_error_types() -> None:

    print("=== Garden Error Types Demo ===")

    print("\nTesting ValueError...")
    temp_str = "abc"
    try:
        int(temp_str)
    except ValueError:
        print("Caught ValueError: invalid literal for int()")

    print("\nTesting ZeroDivisionError...")
    a: int = 12
    try:
        a = int(a / 0)
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")

    print("\nTesting FileNotFoundError...")
    try:
        fd = open("missing.txt")
        fd.close()
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")

    print("\nTesting KeyError...")
    furniture = {"element1": "table", "element2": "chair"}
    try:
        print(furniture["_plant"])
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'")

    print("\nTesting multiple errors together...")
    try:
        garden_operations()
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")

    print("\nAll error types tested successfully!")


def main() -> None:
    test_error_types()


if __name__ == "__main__":
    main()
