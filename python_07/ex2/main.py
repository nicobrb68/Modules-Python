from ex2.EliteCard import EliteCard


def main():

    print("\n=== DataDeck Ability System ===\n")

    card1 = EliteCard("Arcane Warrior", 4, "Legendary", 5, 10)
    card2 = EliteCard("Enemy", 2, "common", 5, 10)
    card3 = EliteCard("Enemy1", 2, "common", 5, 10)
    card4 = EliteCard("Enemy2", 2, "common", 5, 10)
    print("EliteCard capabilities:")
    print("Card: ['play', 'get_card_info', 'is_playable']")
    print("Combatable: ['attack', 'defend', 'get_combat_stats']")
    print("Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']")

    print("\nPlaying Arcane Warrior (Elite Card):\n")

    print("Combat phase:")
    print(f"Attack result: {card1.attack(card2)}")
    print(f"Defense result: {card1.defend(2)}")

    print("\nMagic phase:")
    enemy_list = [card3.name, card4.name]
    print(f"Spell cast: {card1.cast_spell("FireBall", enemy_list)} ")
    print(f"Mana channel: {card1.channel_mana(3)}")

    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    main()
