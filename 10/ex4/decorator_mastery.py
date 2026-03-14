from functools import wraps
from time import time, sleep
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


def power_validator(min_power: int) -> callable:
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            power = 0
            for arg in args:
                if isinstance(arg, int):
                    power = arg
                    break
            if power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print("Spell failed, retrying...")
            return f"Spell casting failed after {max_attempts} attemps"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) >= 3:
            if name.replace(" ", "").isalpha():
                return True
        return False

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        result = f"Successfully cast {spell_name} with {power} power"
        return result


def main() -> None:
    print("\nTesting spell timer...")

    @spell_timer
    def fireball() -> str:
        sleep(0.101)
        return "Fireball cast!"
    print(f"Result: {fireball()}")

    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Merlin"))
    print(MageGuild.validate_mage_name("Jo"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))

    print("\nTesting retry_spell (Failure):")

    @retry_spell(max_attempts=3)
    def unstable_portal() -> str:
        raise ValueError("Portal collapsed!")
    print(unstable_portal())

    print("\nTesting retry_spell (Eventual Success):")
    attempt_count = 0

    @retry_spell(max_attempts=3)
    def summon_familiar() -> str:
        nonlocal attempt_count
        attempt_count += 1
        if attempt_count < 2:
            raise RuntimeError("Familiar resisted!")
        return "Familiar summoned successfully!"

    print(summon_familiar())

    print("\nTesting standalone power_validator:")

    @power_validator(min_power=50)
    def ultimate_attack(target: str, power: int) -> str:
        return f"Ultimate attack obliterated {target}!"

    print(ultimate_attack("Dragon", 60))
    print(ultimate_attack("Goblin", 20))


if __name__ == "__main__":
    main()
