

def ft_garden_data() -> None:
    """
        Manage and display a registry of plants.

    Defines an internal Plant class and prints details for several
    predefined plant instances to the console.
    """
    class Plant:
        """define a Plant class with unique caracteristic"""
        def __init__(self, name, height, age):
            self.name = name
            self.height = height
            self.age = age

        def print_info(self):
            """print info about object instance"""
            print(f"{self.name}: {self.height}cm, {self.age} days old")

    object_1 = Plant("Rose", 25, 30)
    object_2 = Plant("Sunflower", 80, 45)
    object_3 = Plant("Cactus", 15, 120)

    print("=== Garden Plant Registry ===")
    object_1.print_info()
    object_2.print_info()
    object_3.print_info()


def main():
    ft_garden_data()


if __name__ == "__main__":
    main()
