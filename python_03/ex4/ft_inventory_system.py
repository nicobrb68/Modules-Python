import sys


def main() -> None:

    arguments: list[str] = sys.argv[1:]
    inventory: dict[str, int] = {}

    for arg in arguments:
        if ":" not in arg:
            print("Error: Invalid format.")
            return

        parts: list[str] = arg.split(":")

        if len(parts) == 2:
            name: str = parts[0]
            val_str: str = parts[1]

            try:
                qty: int = int(val_str)
                inventory.update({name: qty})
            except ValueError:
                print(f"Error: '{val_str}' is not a valid number.")
                return

    print("=== Inventory System Analysis ===")

    if len(inventory) == 0:
        print("Inventory is empty.")
        return

    all_quantities: list[int] = list(inventory.values())
    total_units: int = sum(all_quantities)

    print(f"Total items in inventory: {total_units}")
    print(f"Unique item types: {len(inventory)}")

    print("\n=== Current Inventory ===")
    for item, qty in inventory.items():
        percentage: float = (qty / total_units) * 100
        print(f"{item}: {qty} units ({percentage:.1f}%)")

    print("\n=== Inventory Statistics ===")

    max_val: int = max(all_quantities)
    min_val: int = min(all_quantities)
    most_abundant: str = ""
    least_abundant: str = ""

    for item, qty in inventory.items():
        if qty == max_val:
            most_abundant = item
        if qty == min_val:
            least_abundant = item
    print(f"Most abundant: {most_abundant} ({max_val} units)")
    print(f"Least abundant: {least_abundant} ({min_val} unit)")

    print("\n=== Item Categories ===")

    moderate: dict[str, int] = {}
    for key, value in inventory.items():
        if value > 3:
            moderate[key] = value

    scarce: dict[str, int] = {}
    for key, value in inventory.items():
        if value <= 3:
            scarce[key] = value

    print(f"Moderate: {moderate}")
    print(f"Scarce: {scarce}")

    print("\n=== Management Suggestions ===")

    restock: list[str] = [item for item, qty in inventory.items() if qty == 1]
    print(f"Restock needed: {restock}")

    print("\n=== Dictionary Properties Demo ===")

    print(f"Dictionary keys: {list(inventory.keys())}")
    print(f"Dictionary values: {all_quantities}")
    check = inventory.get("sword")
    exists: bool = check is not None
    print(f"Sample lookup - 'sword' in inventory: {exists}")


if __name__ == "__main__":
    main()
