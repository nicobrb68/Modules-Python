

def ft_plant_growth() -> None:
    """
    Simulates a 7-day plant growth cycle.

    Defines an internal Plant class, initializes a rose, and simulates
    daily growth and aging before displaying the weekly results.
    """
    class Plant:
        """Represents a plant with growth and aging capabilities."""
        def __init__(self, name, height, age):
            self.name = name
            self.height = height
            self.age = age
            self.growth = 0

        def get_info(self):
            """Print the current status of the plant."""
            print(f"{self.name}: {self.height}cm, {self.age} days old")

        def grow(self):
            """Increase plant height by 1cm."""
            self.height += 1
            self.growth += 1

        def age_(self):
            """Increase plant age by 1 day."""
            self.age += 1

    garden_plants = [
        Plant("Rose", 25, 30)
    ]
    count = 1
    print(f"=== Day {count} ===")
    for item in garden_plants:
        item.get_info()
    for i in range(6):
        for item in garden_plants:
            item.grow()
            item.age_()

        count += 1
    print("=== Day 7 ===")
    for item in garden_plants:
        item.get_info()
        print(f"Growth this week: +{item.growth}cm")


def main():
    ft_plant_growth()


if __name__ == "__main__":
    main()
