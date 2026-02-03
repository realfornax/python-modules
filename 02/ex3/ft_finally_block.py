class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    try:
        for plant in plant_list:
            if plant is None:
                raise WaterError(f"Cannot water {plant} - Invalid plant!")
            elif plant == "":
                raise PlantError("Plant name cannot be empty!")
            else:
                print(f"Watering {plant}")
    except (WaterError, PlantError) as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    print("=== Garden Watering System ===")
    print()
    print("Testing normal watering...")
    good_list = ["tomato", "lettuce", "carrots"]
    try:
        water_plants(good_list)
    except (WaterError, PlantError) as e:
        print(e)
    finally:
        print("Watering completed successfully!")
    print()
    print("Testing with error...")
    bad_list = ["tomato", None]
    try:
        water_plants(bad_list)
    except (WaterError, PlantError) as e:
        print(e)
    finally:
        print()
        print("Cleanup always happen, even with error!")


if __name__ == "__main__":
    test_watering_system()
