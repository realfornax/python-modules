import alchemy
import alchemy.elements


def sacred_scroll() -> None:
    print("\n=== Sacred Scroll Mastery ===\n")
    print("Testing direct module access:")
    Fire = alchemy.elements.create_fire()
    Water = alchemy.elements.create_water()
    Earth = alchemy.elements.create_earth()
    Air = alchemy.elements.create_air()
    print(f"alchemy.elements.create_fire(): {Fire}")
    print(f"alchemy.elements.create_water(): {Water}")
    print(f"alchemy.elements.create_earth(): {Earth}")
    print(f"alchemy.elements.create_air(): {Air}\n")
    print("Testing package-level access:")
    print(f"alchemy.create_fire(): {alchemy.create_fire()}")
    print(f"alchemy.create_water(): {alchemy.create_water()}")
    try:
        print(f"alchemy.create_earth(): {alchemy.create_earth()}")
    except AttributeError:
        print("alchemy.create_earth(): AttributeError - not exposed")
    try:
        print(f"alchemy.create_air(): {alchemy.create_air()}")
    except AttributeError:
        print("alchemy.create_air(): AttributeError - not exposed")
    print("\nPackage metadata:")
    print(f"Version: {alchemy.__version__}")
    print(f"Author: {alchemy.__author__}")


if __name__ == "__main__":
    sacred_scroll()
