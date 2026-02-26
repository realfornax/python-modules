def import_transmutation() -> None:
    print("\n=== Import Transmutation Mastery ===\n")
    print("Method 1 - Full module import")
    import alchemy.elements
    fire = alchemy.elements.create_fire()
    print(f"alchemy.elements.create_fire(): {fire}")
    print("\nMethod 2 - Specific function import")
    from alchemy.elements import create_water
    water = create_water()
    print(f"create_water(): {water}")
    print("\nMethod 3 - Aliased import:")
    from alchemy.potions import healing_potion as heal
    healing = heal(fire, water)
    print(f"heal(): {healing}")
    from alchemy.potions import strength_potion
    from alchemy.elements import create_earth, create_fire
    earth = create_earth()
    fire = create_fire()
    potion = strength_potion(earth, fire)
    print("\nMethod 4 - Multiple imports:")
    print(f"create_earth(): {earth}")
    print(f"create_fire(): {fire}")
    print(f"strength_potion(): {potion}")
    print("\nAll import transmutation methods mastered")


if __name__ == "__main__":
    import_transmutation()
