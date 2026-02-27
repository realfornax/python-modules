from alchemy.grimoire import spellbook, validator


def circular_curse() -> None:
    print("\n=== Circular Curse Breaking ===\n")
    print("Testing ingredient validation:")
    fire_air = validator.validate_ingredients("fire air")
    dragon_scales = validator.validate_ingredients("dragon scales")
    print(f"validate_ingredients(\"fire air\"): {fire_air}")
    print(f"validate_ingredients(\"dragon scales\"): {dragon_scales}")
    print("\nTesting spell recording with validation:")
    fireball = spellbook.record_spell("Fireball", "fire air")
    dark_magic = spellbook.record_spell("Dark Magic", "shadow")
    print(f"record_spell(\"Fireball\", \"fire air\"): {fireball}")
    print(f"record_spell(\"Dark Magic\", \"shadow\"): {dark_magic}")
    print("\nTesting late import technique:")
    lightning = spellbook.record_spell("Lightning", "air")
    print(f"record_spell(\"Lightning\", \"air\"): {lightning}")
    print("\nCircular dependency curse avoided using late imports!")
    print("All spells processed safely!")


if __name__ == "__main__":
    circular_curse()
