from alchemy.grimoire import validator


def circular_curse() -> None:
    print("\n=== Circular Curse Breaking ===\n")
    print("Testing ingredient validation:")
    fire_air = validator.validate_ingredients("fire air")
    dragon_scales = validator.validate_ingredients("dragon scales")
    print(f"validate_ingredients(\"fire air\"): {fire_air}")
    print(f"validate_ingredients(\"dragon scales\"): {dragon_scales}")


if __name__ == "__main__":
    circular_curse()
