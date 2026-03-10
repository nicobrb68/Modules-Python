

def ft_plant_factory() -> None:
    """
    Creates and lists plant objects from a data dictionary.
    """
    class Plant:
        def __init__(self, name, height, age):
            """Initialize a new plant instance."""
            self.name = name
            self.height = height
            self.age = age

    data_plants = [
        {"name": "Rose", "height": 25, "age": 30},
        {"name": "Sunflower", "height": 80, "age": 45},
        {"name": "Cactus", "height": 5, "age": 90},
        {"name": "Oak", "height": 200, "age": 365},
        {"name": "Fern", "height": 15, "age": 120}
        ]

    garden_plants = []

    for data in data_plants:
        new_plants = Plant(
            data["name"],
            data["height"],
            data["age"]
            )
        garden_plants.append(new_plants)

    print("=== Plant Factory Output ===")
    count = 0
    for item in garden_plants:
        print(f"Created: {item.name} ({item.height}cm, {item.age} days)")
        count += 1
    print(f"\nTotal plants created: {count}")


def main():
    ft_plant_factory()


if __name__ == "__main__":
    main()
