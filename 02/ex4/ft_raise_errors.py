def check_plant_health(plant_name: str,
                       water_level: int, sunlight_hours: int) -> None:
    if plant_name == "":
        raise ValueError("Plant name cannot be empty!")
    elif water_level > 10:
        raise ValueError(f"Water level {water_level} is too hight (max 10)")
    elif sunlight_hours < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too low (min 2)")
    else:
        print(f"Plant '{plant_name}' is healthy!")


def test_plant_checks():
    print("=== Garden Plant Health Checker ===")
    print()
    print("Testing good value...")
    try:
        check_plant_health("tomato", 5, 5)
    except ValueError as e:
        print(f"Error: {e}")
    print()
    print("Testing good value...")
    try:
        check_plant_health("", 5, 5)
    except ValueError as e:
        print(f"Error: {e}")
    print()
    print("Testing good value...")
    try:
        check_plant_health("tomato", 15, 5)
    except ValueError as e:
        print(f"Error: {e}")
    print()
    print("Testing good value...")
    try:
        check_plant_health("tomato", 5, 0)
    except ValueError as e:
        print(f"Error: {e}")
    print()
    print("All error raising test completed!")


if __name__ == "__main__":
    test_plant_checks()
