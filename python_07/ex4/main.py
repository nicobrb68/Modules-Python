from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main():

    print("\n=== DataDeck Tournament Platform ===\n")

    platform = TournamentPlatform()
    dragon = TournamentCard("dragon_001", 3, "epic", 7, 10)
    wizard = TournamentCard("wizard_001", 2, "common", 5, 4)
    id_dragon = platform.register_card(dragon)
    id_wizard = platform.register_card(wizard)

    print("Registering Tournament Cards...\n")

    t_stats = dragon.get_tournament_stats()

    print(f"Fire Dragon (ID: {t_stats["id"]})")
    print("- Interfaces: [Cards, Combatable, Rankable]")
    print(f"- Rating {t_stats["rating"]}")
    print(f"- Record: {t_stats["record"]}")

    t_stats2 = wizard.get_tournament_stats()

    print(f"\nIce Wizard (ID: {t_stats2["id"]})")
    print("- Interfaces: [Cards, Combatable, Rankable]")
    print(f"- Rating {t_stats2["rating"]}")
    print(f"- Record: {t_stats2["record"]}")

    print("\nCreating tournament match...")
    print(f"Match result:{platform.create_match(id_dragon, id_wizard)}\n")

    print("Tournament Leaderboard:")
    leaderboard = platform.get_leaderboard()
    for rank, card in enumerate(leaderboard, 1):
        stats = card.get_tournament_stats()
        print(f"{rank}. {card.name} - "
              f"Rating: {stats['rating']} ({stats['record']})")

    print("\nPlatform Report:")
    print(f"{platform.generate_tournament_report()}\n")

    print("=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
