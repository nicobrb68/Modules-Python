
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):

    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        self.health = health
        self.attack_value = attack

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Elite card summoned"
        }

    def attack(self, target) -> dict:

        target.defend(self.attack_value)

        return {
            "attacker": self.name,
            "target": target.name,
            "damage": self.attack_value,
            "combat_type": "melee"
        }

    def defend(self, incoming_damage: int) -> dict:
        if self.health > incoming_damage:
            self.health -= incoming_damage
            res = True
        else:
            self.health = 0
            res = False
        return {
            "defender": self.name,
            "damage_taken": incoming_damage,
            "damage_blocked": 3,
            "still_alive": res
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack": self.attack_value,
            "health": self.health
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": self.cost
        }

    def get_magic_stats(self) -> dict:
        return {
            "magic_type": "Arcane",
            "proficiency": "Elite"
        }

    def channel_mana(self, amount: int) -> dict:
        return {
            "channeled": amount,
            "total_mana": amount + self.cost
        }
