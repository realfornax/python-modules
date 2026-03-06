from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveSrategy
from ex3.GameEngine import GameEngine


def main() -> None:
    print("\n=== DataDeck Game Engine ===\n")
    print("Configuring Fantasy Card Game...")

    factory = FantasyCardFactory()
    strategy = AggressiveSrategy()
    engine = GameEngine()

    engine.configure_engine(factory, strategy)
    print("Factory: FanstasyCardFactory")
    print(f"Strategy: {strategy.get_strategy_name()}")
    print(f"Available types: {factory.get_supported_types()}")

    print("\nSimulating aggressive turn...")
    engine.create_hand()
    print(f"Hand: {engine.get_hand_display()}")

    print("\nTurn execution:")
    print(f"Strategy: {strategy.get_strategy_name()}")
    print(f"Actions: {engine.simulate_turn()}")

    print("\nGame Report:")
    print(f"{engine.get_engine_status()}")
    print(
        "\nAbstract Factory + Strategy Pattern: Maximum flexibility achieved"
        )


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
