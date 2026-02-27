import alchemy.elements
from alchemy.elements import create_water
from alchemy.potions import healing_potion as heal
from alchemy.elements import create_earth, create_fire
from alchemy.potions import strength_potion


def import_transmutation() -> None:
    print("\n=== Import Transmutation Mastery ===\n")
    print("Method 1 - Full module import")
    fire = alchemy.elements.create_fire()
    print(f"alchemy.elements.create_fire(): {fire}")
    print("\nMethod 2 - Specific function import")
    water = create_water()
    print(f"create_water(): {water}")
    print("\nMethod 3 - Aliased import:")
    healing = heal()
    print(f"heal(): {healing}")
    earth = create_earth()
    fire = create_fire()
    potion = strength_potion()
    print("\nMethod 4 - Multiple imports:")
    print(f"create_earth(): {earth}")
    print(f"create_fire(): {fire}")
    print(f"strength_potion(): {potion}")
    print("\nAll import transmutation methods mastered")


if __name__ == "__main__":
    import_transmutation()
