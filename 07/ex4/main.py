from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main() -> None:
    print("\n=== DataDeck Tournament Platform ===\n")
    platform = TournamentPlatform()

    dragon = TournamentCard("Fire Dragon", 5, "Legendary", "dragon_001", 1200)
    wizard = TournamentCard("Ice Wizard", 4, "Epic", "wizard_001", 1150)

    platform.register_card(dragon)
    platform.register_card(wizard)

    print("Registering Tournament Cards...\n")
    print(dragon.get_info())
    print()
    print(wizard.get_info())

    print("\nCreating tournament match...")
    result = platform.create_match("dragon_001", "wizard_001")
    print(f"Match result: {result}")

    print("\nTournament Leaderboard:")
    for line in platform.get_leaderboard():
        print(line)

    print("\nPlatform Report:")
    print(platform.generate_tournament_report())

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
