from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):

    def execute_turn(self, hand: list, battlefield: list) -> dict:
        stats = {
            "cards_played": [],
            "mana_used": 0,
            "targets_attacked": [],
            "damage_dealt": 0
        }
        for card in hand:
            stats["cards_played"].append(card.name)
            stats["mana_used"] += card.cost

            if hasattr(card, "attack"):
                stats["damage_dealt"] += card.attack
            elif hasattr(card, "attack_value"):
                stats["damage_dealt"] += card.attack_value

        for target in battlefield:
            stats["targets_attacked"].append(target.name)
        return stats

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        return available_targets
