def achievement_tracker() -> None:
    print("=== Achievement Tracker System ===\n")

    alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    bob = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie = {"level_10", "treasure_hunter", "boss_slayer", "speed_demon",
               "perfectionist"}

    print("Player alice achievements:", alice)
    print("Player bob achievements:", bob)
    print("Player charlie achievements:", charlie)

    print("=== Achievement Analytics ===\n")
    unique = alice.union(bob, charlie)
    print("All unique achievements", unique)
    print("Total unique achievements", len(unique))

    common = alice.intersection(bob, charlie)
    alice_only = alice.difference(bob, charlie)
    bob_only = bob.difference(alice, charlie)
    charlie_only = charlie.difference(alice, bob)
    rare = alice_only.union(bob_only, charlie_only)
    print(f"\nCommon to all players: {common}")
    print(f"Rare achievemnts (1 player): {rare}")

    alice_bob = alice.intersection(bob)
    alice_unique = alice.difference(bob)
    bob_unique = bob.difference(alice)
    print("\nAlice vs bob common:", alice_bob)
    print("Alice unique:", alice_unique)
    print("Bob unique:", bob_unique)


if __name__ == "__main__":
    achievement_tracker()
