def mage_counter() -> callable:
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> callable:
    pass


def enchantment_factory(enchantment_type: str) -> callable:
    pass


def memory_vault() -> dict[str, callable]:
    pass


def main() -> None:
    print("\nTesting mage counter...")
    counter = mage_counter()
    print(f"Call 1: {counter()}")
    print(f"Call 2: {counter()}")
    print(f"Call 3: {counter()}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
