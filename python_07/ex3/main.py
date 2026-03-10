from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine


def main():
    print("\n=== DataDeck Game Engine ===\n")

    factory = FantasyCardFactory()
    strat = AggressiveStrategy()
    engine = GameEngine()

    engine.configure_engine(factory, strat)

    print("Configuring Fantasy Card Game...")
    print(f"Factory: {type(engine.factory).__name__}")
    print(f"Strategy: {strat.get_strategy_name()}")
    print(f"Available types: {factory.get_supported_types()}")

    print("\nSimulating aggressive turn...")
    temp_hand = factory.create_themed_deck(3)["cards"]
    formatted_hand = [f"{c.name} ({c.cost})" for c in temp_hand]
    print(f"Hand: {formatted_hand}\n")

    report = engine.simulate_turn()

    print("\nGame Report:")
    print(f"{report}")

    print("\nAbstract Factory + Strategy Pattern: "
          "Maximum flexibility  achieved!")


if __name__ == "__main__":
    main()
