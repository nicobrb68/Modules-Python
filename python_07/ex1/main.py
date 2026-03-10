from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def main():

    game_state: dict = {}
    deck = Deck()
    spell = SpellCard("Lightning Bolt", 3, "rare", "Deal 3 damage to target")
    dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    crystal = ArtifactCard("Mana Crystal", 2, "epic", 5,
                           "Deal 3 damage to target")
    deck.add_card(spell)
    deck.add_card(dragon)
    deck.add_card(crystal)

    print("\n=== DataDeck Deck Builder ===\n")

    print("Building deck with different card types...")
    print(f"Deck stats: {deck.get_deck_stats()}")

    print("\nDrawing and playing cards:\n")

    deck.shuffle()
    card1 = deck.draw_card()
    print(f"Drew: {card1.name} ({card1.get_card_info()["type"]})")
    print(f"Play result: {card1.play(game_state)}")

    card2 = deck.draw_card()
    print(f"\nDrew: {card2.name} ({card2.get_card_info()["type"]})")
    print(f"Play result: {card2.play(game_state)}")

    card3 = deck.draw_card()
    print(f"\nDrew: {card3.name} ({card3.get_card_info()["type"]})")
    print(f"Play result: {card3.play(game_state)}")

    print("\nPolymorphism in action: "
          "Same interface, different card behaviors!")


if __name__ == "__main__":
    main()
