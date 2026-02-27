from .validator import validate_ingredients


def record_spell(spell_name: str, ingredients: str) -> str:
    validate_result = validate_ingredients(ingredients)
    if "INVALID" in validate_result:
        return f"Speel rejected: {spell_name} ({validate_result})"
    return f"Spell recored: {spell_name} ({validate_result})"
