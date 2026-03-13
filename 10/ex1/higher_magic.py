def spell_combiner(spell1: callable, spell2: callable) -> callable:
    def combined(*args, **kwargs):
        result1 = spell1(*args, **kwargs)
        result2 = spell2(*args, **kwargs)
        return (result1, result2)
    return combined


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    def multiply(*args, **kwargs):
        damage = base_spell(*args, **kwargs)
        return damage * multiplier
    return multiply


def conditional_caster(condition: callable, spell: callable) -> callable:
    def check(*args, **kwargs):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"
    return check


def spell_sequence(spells: list[callable]) -> callable:
    def sequence(*args, **kwargs):
        result = []
        for spell in spells:
            result.append(spell(*args, **kwargs))
        return result
    return sequence


def main() -> None:
    print("\nTesting spell combiner...")

    def fireball(target: str) -> str:
        return f"Fireball hits {target}"

    def heal(target: str) -> str:
        return f"Heals {target}"

    combiner = spell_combiner(fireball, heal)
    result = combiner("Dragon")
    print(f"{result[0]}, {result[1]}")
    print("\nTesting power amplifier...")

    def base_spell() -> int:
        return 10

    amplified = power_amplifier(base_spell, 3)
    print(f"Original: 10, Amplified: {amplified()}")
    print("\nTesting conditional_caster...")

    def dragon(target: str) -> bool:
        return target == "Dragon"

    caster = conditional_caster(dragon, fireball)
    print(caster("Dragon"))
    print(caster("Golbin"))

    print("\nTesting spell_sequence...")
    sequence = spell_sequence([fireball, heal])
    print(sequence("Dragon"))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERROR", e)
