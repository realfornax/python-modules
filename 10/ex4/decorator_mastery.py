from functools import wraps
from time import time
from typing import Any


def spell_timer(func: callable) -> callable:
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}..")
        start = time()
        result = func(*args, **kwargs)
        end = time()

        timeline = end - start
        print(f"Spell completed in {timeline:.3f} seconds")
        return result
    return wrapper


def main() -> None:
    print("Testing spell timer...")


if __name__ == "__main__":
    main()
