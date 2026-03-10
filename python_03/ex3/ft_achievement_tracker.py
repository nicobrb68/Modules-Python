def main() -> None:

    print("=== Achievement Tracker System ===\n")

    alice: set[str] = {"first_kill", "level_10",
                       "treasure_hunter", "speed_demon"}
    bob: set[str] = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie: set[str] = {"level_10", "treasure_hunter",
                         "boss_slayer", "speed_demon", "perfectionist"}

    set_achievement: set[str] = alice.union(charlie, bob)
    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")

    print("\n=== Achievement Analytics ===")

    print(f"All unique achievements: {set_achievement}")
    print(f"Total unique achievements: {len(set_achievement)}")

    print(f"\nCommon to all players: {alice.intersection(bob, charlie)}")
    only_a: set[str] = alice.difference(bob, charlie)
    only_b: set[str] = bob.difference(alice.union(charlie))
    only_c: set[str] = charlie.difference(bob.union(alice))
    rare: set[str] = only_a.union(only_b, only_c)
    print(f"Rare achievement (1 player): {rare}")

    print(f"\nAlice vs Bob common: {alice.intersection(bob)}")
    print(f"Alice unique: {alice.difference(bob)}")
    print(f"Bob unique: {bob.difference(alice)}")


if __name__ == "__main__":
    main()
