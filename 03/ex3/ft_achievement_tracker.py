def achievement_tracker() -> None:
    print("=== Achievement Tracker System ===")
    print()
    alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    bob = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie = {"level_10", "treasure_hunter", "boss_slayer", "speed_demon",
               "perfectionist"}
    print("Player alice achievements:", alice)
    print("Player bob achievements:", bob)
    print("Player charlie achievements:", charlie)
    print()
    print("=== Achievement Analytics ===")
    unique = alice.union(bob, charlie)
    print("All unique achievements", unique)
    print("Total unique achievements", len(unique))
    print()
    common = alice.intersection(bob, charlie)
    rare = alice.difference(bob, charlie)
    print(f"Common to all players: {common}")
    print(f"Rare achievemnts ({len(rare)}): {rare}")


if __name__ == "__main__":
    achievement_tracker()
