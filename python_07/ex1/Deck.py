from ex0.Card import Card
import random


class Deck():
    def __init__(self) -> None:
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for card in self.cards:
            if card.name == card_name:
                self.cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        if not self.cards:
            return None
        else:
            return self.cards.pop(0)

    def get_deck_stats(self) -> dict:
        stats: dict = {
            "total_cards": len(self.cards),
            "creatures": 0,
            "spells": 0,
            "artifacts": 0,
            "avg_cost": 0.0
        }
        if not self.cards:
            return stats

        total_cost: int = 0
        for card in self.cards:

            info = card.get_card_info()
            total_cost += info["cost"]
            if info["type"] == "Creature":
                stats["creatures"] += 1
            elif info["type"] == "Spell":
                stats["spells"] += 1
            elif info["type"] == "Artifact":
                stats["artifacts"] += 1

        stats["avg_cost"] = round(total_cost / len(self.cards), 1)
        return stats
