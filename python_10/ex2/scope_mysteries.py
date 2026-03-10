def mage_counter() -> callable:
    count = 0

    def counting() -> int:
        nonlocal count
        count += 1
        return count
    return counting


def spell_accumulator(initial_power: int) -> callable:
    power = initial_power

    def amp(addition) -> int:
        nonlocal power
        power += addition
        return power
    return amp


def enchantment_factory(enchantment_type: str) -> callable:

    def enchanted(item: str) -> str:
        return (f"{enchantment_type} {item}")
    return enchanted


def memory_vault() -> dict[str, callable]:
    vault = {}

    def store(key, value):
        vault[key] = value

    def recall(key):
        if key in vault:
            return vault[key]
        else:
            return "Memory not found"
    return {
        "store": store,
        "recall": recall
    }


def main():

    print("\nTesting mage counter...")
    res = mage_counter()
    print(f"Call 1: {res()}")
    print(f"Call 2: {res()}")
    print(f"Call 3: {res()}")

    print("\nTesting enchantment factory...")
    type1 = enchantment_factory("Flaming")
    type2 = enchantment_factory("Frozen")
    print(type1("Sword"))
    print(type2("Shield"))


if __name__ == "__main__":
    main()
