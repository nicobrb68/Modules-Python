from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def __init__(self) -> None:
        self.factory = None
        self.strategy = None
        self.turns_simulated = 0
        self.total_damage = 0
        self.cards_created = 0

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy

    def simulate_turn(self) -> dict:
        if not self.factory or not self.strategy:
            raise ValueError("Engine not configured!")

        deck_data = self.factory.create_themed_deck(3)
        hand = deck_data["cards"]
        self.cards_created += len(hand)

        enemy = self.factory.create_creature("Enemy Player")
        battlefield = [enemy]

        print("Turn execution:")
        print(f"Strategy: {self.strategy.get_strategy_name()}")

        turn_result = self.strategy.execute_turn(hand, battlefield)

        print(f"Actions: {turn_result}")

        self.turns_simulated += 1
        self.total_damage += turn_result.get("damage_dealt", 0)

        return {
            'turns_simulated': self.turns_simulated,
            'strategy_used': self.strategy.get_strategy_name(),
            'total_damage': self.total_damage,
            'cards_created': self.cards_created
        }

    def get_engine_status(self) -> dict:
        return {
            "configured": (self.factory is not None
                           and self.strategy is not None),
            "turns": self.turns_simulated
        }
