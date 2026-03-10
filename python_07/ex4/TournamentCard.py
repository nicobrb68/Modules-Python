from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):

    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        self.attack_value = attack
        self.health = health
        self.rating = 1000
        self.wins = 0
        self.losses = 0

    def get_card_info(self) -> dict:
        info: dict = {"name": self.name,
                      "cost": self.cost,
                      "rarity": self.rarity,
                      "rating": self.rating
                      }
        return info

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Registred for tournament"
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

    def calculate_rating(self) -> int:
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating += (16 * wins)

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.rating -= (16 * losses)

    def get_rank_info(self) -> dict:
        return {
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses
        }

    def get_tournament_stats(self) -> dict:
        return {
            "id": self.name,
            "rating": self.rating,
            "record": f"{self.wins}-{self.losses}"
        }
