

def ft_plant_types() -> None:
    """Initialize and demonstrate various plant classes."""
    class Plant:
        """Base class representing a general plant."""
        def __init__(self, name, height, age):
            self.name = name
            self.height = height
            self.age = age

    class Flower(Plant):
        def __init__(self, name, height, age, color):

            super().__init__(name, height, age)
            self.color = color

        def bloom(self):
            """Print a message about the flower blooming."""
            print(f"{self.name} is blooming beautifully!")

        def get_info(self):
            """Display general information about the flower."""
            intro = f"\n{self.name} (Flower): {self.height}cm,"
            print(f"{intro} {self.age} days, {self.color} color")

    class Tree(Plant):
        """Represents a tree with shade calculation."""
        def __init__(self, name, height, age, trunk_diameter):
            super().__init__(name, height, age)
            self.trunk_diameter = trunk_diameter

        def get_info(self):
            """Display general information about the tree."""
            intro = f"\n{self.name} (Tree): {self.height}cm,"
            print(f"{intro} {self.age} days, {self.trunk_diameter}cm diameter")

        def produce_shade(self):
            """Calculate and print the shade area provided by the tree."""
            r = self.trunk_diameter / 2
            shade = (3.14 + 3.14) * r * self.height
            shade = shade / 1000
            print(f"{self.name} provides {shade:.0f} square meters of shade")

    class Vegetable(Plant):
        """Represents a vegetable with nutritional info."""
        def __init__(self,
                     name,
                     height,
                     age,
                     harvest_season,
                     nutritional_value
                     ):
            super().__init__(name, height, age)
            self.harvest_season = harvest_season
            self.nutritional_value = nutritional_value

        def get_info(self):
            """Display general information about the vegetable."""
            intro = f"\n{self.name} (Vegetable): {self.height}cm,"
            print(f"{intro} {self.age} days, {self.harvest_season} harvest")

        def print_nutritional(self):
            """Display the nutritional benefits of the vegetable."""
            print(f"{self.name} is rich in {self.nutritional_value}")

    print("=== Garden Plant Types ===")

    Rose = Flower("Rose", 25, 30, "red")
    Lily = Flower("Lily", 35, 45, "white")

    Rose.get_info()
    Rose.bloom()
    Lily.name

    Oak = Tree("Oak", 500, 1825, 50)
    Pine = Tree("Pine", 250, 489, 30)

    Oak.get_info()
    Oak.produce_shade()
    Pine.name

    Tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin c")
    Carrots = Vegetable("Carrot", 30, 45, "autumn", "vitamin b2")
    Carrots.name

    Tomato.get_info()
    Tomato.print_nutritional()


def main():
    ft_plant_types()


if __name__ == "__main__":
    main()
