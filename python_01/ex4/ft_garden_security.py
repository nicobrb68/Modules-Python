

def ft_garden_security() -> None:
    """
    Simulates a secure plant management system with data validation.
    """
    class SecurePlant:
        """Represents a plant with protected attributes and validation logic"""
        def __init__(self, name, height, age):
            """Initialize the plant and security validation for attributes"""
            self.name = name
            self.__height = 0
            self.__age = 0

            print("=== Garden Security System ===")
            print(f"Plant created: {self.name}")
            self.set_height(height)
            self.set_age(age)

        def set_height(self, new_height):
            """Validate and update the plant's height."""
            if new_height < 0:
                intro = "Invalid operation attempted:"
                print(f"{intro} height {new_height}cm [REJECTED]")
                print("Security: Negative height rejected")
            else:
                self.__height = new_height
                print(f"Height updated: {new_height}cm [OK]")

        def set_age(self, new_age):
            """Validate and update the plant's age."""
            intro = "Invalid operation attempted:"
            if new_age < 0:
                print(f"{intro} age {new_age} days [REJECTED]")
                print("Security: Negative age rejected")
            else:
                self.__age = new_age
                print(f"Age updated: {new_age} days [OK]\n")

        def get_age(self):
            """Return the current age of the plant."""
            return self.__age

        def get_height(self):
            """Return the current height of the plant."""
            return self.__height

        def get_print_current(self):
            """Print a summary of the plant's current state."""
            intro = f"Current plant: {self.name} "
            print(f"{intro}({self.get_height()}cm, {self.get_age()} days)")

    my_plant = SecurePlant("Rose", 25, 30)
    my_plant.set_height(-5)
    my_plant.get_print_current()


def main():
    ft_garden_security()


if __name__ == "__main__":
    main()
