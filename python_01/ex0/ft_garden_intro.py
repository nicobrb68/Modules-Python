

def main():
    ft_garden_intro()


def ft_garden_intro() -> None:
    """This fonction displays information about plant in my garden"""
    name = "Rose"
    height = 25
    age = 30
    print("=== Welcome to My Garden ===")
    print("Plant:", name)
    print(f"Height: {height}cm")
    print(f"Age: {age} days\n")
    print("=== End of Program ===")


if __name__ == "__main__":
    main()
