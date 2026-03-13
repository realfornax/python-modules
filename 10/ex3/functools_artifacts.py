from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul


def spell_reducer(spells: list[int], operation: str) -> int:
    if operation == "add":
        function = add
    elif operation == "multiply":
        function = mul
    elif operation == "max":
        function = max
    elif operation == "min":
        function = min
    else:
        raise ValueError("Unknown operation.")
    reducer = reduce(function, spells)
    return reducer


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    result = {
        "fire": partial(base_enchantment, "Fire"),
        "ice": partial(base_enchantment, "Ice"),
        "arcane": partial(base_enchantment, "Arcane")
    }
    return result


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    fibonacci = memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)
    return fibonacci


def spell_dispatcher() -> callable:
    @singledispatch
    def dispatcher(arg) -> str:
        return "Unknown magic type"

    @dispatcher.register(int)
    def _(arg: int) -> str:
        return f"Casting level {arg} spell."

    @dispatcher.register(str)
    def _(arg: str) -> str:
        return f"Incanting the {arg} spell."

    @dispatcher.register(list)
    def _(arg: list) -> str:
        return f"Casting sequence: {', '.join(str(item) for item in arg)}"

    return dispatcher


def main() -> None:
    print("\nTesting spell reducer...")
    spells = [10, 20, 30, 40]

    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")

    print("\nTesting partial enchanter...")

    def apply_enchantment(element: str, item: str) -> str:
        return f"{element}-infused {item}"

    enchanters = partial_enchanter(apply_enchantment)
    print(enchanters["fire"]("Sword"))
    print(enchanters["ice"]("Shield"))

    print("\nTesting memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("\nTesting spell dispatcher...")
    cast_spell = spell_dispatcher()

    print(cast_spell(5))
    print(cast_spell("Fireball"))
    print(cast_spell(["Ice", "Heal"]))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
