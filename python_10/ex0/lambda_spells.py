
def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: "*" + s + "*", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        "max_power": int(max(map(lambda m: m["power"], mages))),
        "min_power": int(min(map(lambda m: m["power"], mages))),
        "avg_power": float(round(sum(map(lambda m: m["power"], mages))
                                 / len(mages), 2))
    }


def main():
    print("Testing artifact sorter...")
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'Orb'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'Staff'}
    ]
    sorted_a = artifact_sorter(artifacts)

    print(f"{sorted_a[0]['name']} ({sorted_a[0]['power']} power) "
          f"comes before {sorted_a[1]['name']} ({sorted_a[1]['power']} power)")

    print("\nTesting spell transformer...")

    spells = ["fireball", "heal", "shield"]
    transformed_spells = spell_transformer(spells)

    for spell in transformed_spells:
        print(spell)


if __name__ == "__main__":
    main()
