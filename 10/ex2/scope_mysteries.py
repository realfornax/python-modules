def mage_counter() -> callable:
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> callable:
    def accumulator(amount: int) -> int:
        nonlocal initial_power
        initial_power += amount
        return initial_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> callable:
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchant


def memory_vault() -> dict[str, callable]:
    vault = {}

    def store(key: str, value: str) -> None:
        vault[key] = value

    def recall(key: str) -> str:
        return vault.get(key, "Memory not found")

    result = {
        "store": store,
        "recall": recall
    }
    return result


def main() -> None:
    print("\nTesting mage counter...")
    counter = mage_counter()
    print(f"Call 1: {counter()}")
    print(f"Call 2: {counter()}")
    print(f"Call 3: {counter()}")

    print("\nTesting spell accumulator...")
    spell = spell_accumulator(0)
    print(f"Call 1: {spell(1)}")
    print(f"Call 2: {spell(2)}")
    print(f"Call 3: {spell(3)}")

    print("\nTesting enchantment factory...")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Sheild"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    vault["store"]("ancient_spell", "Fireball")
    print(vault["recall"]("ancient_spell"))
    print(vault["recall"]("fake_spell"))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
