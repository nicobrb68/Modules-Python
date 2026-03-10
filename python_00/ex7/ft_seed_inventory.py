

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed = seed_type.capitalize()
    if (unit == "packets"):
        unit = "packets available"
    elif (unit == "grams"):
        unit = "grams total"
    elif (unit == "area"):
        print(f"{seed} seeds: covers {quantity} square meters")
        return
    else:
        print("Unknown unit type")
        return
    print(f"{seed} seeds: {quantity} {unit}")
