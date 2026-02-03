def garden_operations() -> None:
    print("Testing ValueError...")
    try:
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal of int()")
    print()
    print("Testing ZeroDivistionError...")
    try:
        _ = 1 / 0
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")
    print()
    print("Testing FileNotFoundError...")
    try:
        file = open("missing.txt")
        file.close()
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: No such file '{e.filename}'")
    print()
    print("Testing KeyError...")
    try:
        plant = {"flower": 25}
        print(plant["missing_plant"])
    except KeyError as e:
        print(f"Caught KeyError: {e}")
    print()
    print("Testing multiple errors together...")
    try:
        int("abc")
        _ = 1 / 0
        file = open("missing.txt")
        file.close()
    except (ValueError, ZeroDivisionError, FileNotFoundError):
        print("Caught an error, but program continues!")


def test_error_type() -> None:
    print("=== Garden Error Types Demo ===")
    print()
    garden_operations()
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_type()
