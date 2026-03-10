
from ex0.CreatureCard import CreatureCard


def main():

    print("\n=== DataDeck Card Foundation ===\n")

    print("Testing Abstract Base Class Design:\n")

    dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    print(f"CreatureCard info :\n {dragon.get_card_info()}\n")

    mana: int = 6
    print(f"Playing Fire Dragon with {mana} mana available:")
    print(f"Playable : {dragon.is_playable(mana)}")
    print(f"Play result: {dragon.play({})}\n")

    goblin = CreatureCard("Goblin Warrior", 1, "Trash", 1, 1)
    print("Fire Dragon attacks Goblin Warrior:")
    print(f"Attack result: {dragon.attack_target(goblin)}")
    mana = 3

    print(f"Testing insufficient mana ({mana} availble):")
    print(f"Playable : {dragon.is_playable(mana)}")

    print("\nAbstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()
