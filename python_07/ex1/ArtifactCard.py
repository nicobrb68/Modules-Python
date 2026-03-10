from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: str, durability: int, effect: str) -> None:
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect
        }

    def get_card_info(self) -> dict:
        base_info = super().get_card_info()
        base_info["type"] = "Artifact"
        base_info["durability"] = self.durability
        base_info["effect"] = self.effect
        return base_info

    def activate_ability(self) -> dict:
        return {
            "card":  self.name,
            "effect_activated": self.effect
        }
