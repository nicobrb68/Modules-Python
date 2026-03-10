
from ex0.Card import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 effect_type: str) -> None:
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect_type
        }

    def get_card_info(self) -> dict:
        base_info = super().get_card_info()
        base_info["type"] = "Spell"
        base_info["effect_type"] = self.effect_type
        return base_info

    def resolve_effect(self, targets: list) -> dict:
        effect: dict = {
            "effect": self.effect_type,
            "targets": [t.name for t in targets]
        }
        return effect
