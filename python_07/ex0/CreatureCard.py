
from ex0.Card import Card


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        if attack < 0 or health < 0:
            raise ValueError("Attack and health must be positive")
        self.attack = attack
        self.health = health

    def get_card_info(self) -> dict:
        info: dict = {"name": self.name,
                      "cost": self.cost,
                      "rarity": self.rarity,
                      "type": "Creature",
                      "attack": self.attack,
                      "health": self.health
                      }
        return info

    def play(self, game_state: dict) -> dict:

        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Creature summoned to battlefield"
            }

    def attack_target(self, target) -> dict:
        if self.attack >= target.health:
            target.health = 0
            res = True
        else:
            target.health -= self.attack
            res = False

        return {
            "attacker": self.name,
            "target": target.name,
            "damage_dealt": self.attack,
            "combat_resolved": res
        }
