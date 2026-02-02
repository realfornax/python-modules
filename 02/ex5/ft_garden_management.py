class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class Plant:
    def __init__(self, plant_name: str,
                 water_level: int, sunlight_hours: int) -> None:
        self.plant_name = plant_name
        self.water_level = water_level
        self.sunlight_hours = sunlight_hours


class GardenManager:
    def __init__(self):
        self.garden = []
        self.water_tank = 2

    def add_plant(self, plant_name: str,
                  water_level: int, sunlight_hours: int) -> None:
        try:
            if plant_name == "":
                raise PlantError("Plant name cannot be empty!")
            elif plant_name is None:
                raise ValueError(f"Plant {plant_name} is invalid plant!")
            else:
                plant = Plant(plant_name, water_level, sunlight_hours)
                self.garden += [plant]
                print(f"Added {plant.plant_name} successfully")
        except (PlantError, ValueError) as e:
            print(f"Error adding plant: {e}")

    def water_plants(self):
        print("Opening watering system")
        try:
            for plant in self.garden:
                if self.water_tank <= 0:
                    raise GardenError("Not enough water in tank")
                else:
                    plant.water_level += 1
                    self.water_tank -= 1
                    print(f"Watering {plant.plant_name} - success")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def check_health(self):
        print("Cheking plant health...")
        for plant in self.garden:
            try:
                if plant.water_level > 10:
                    raise WaterError(f"Water level {plant.water_level} "
                                     f"is too high (max 10)")
                elif plant.water_level < 1:
                    raise WaterError(f"Water level {plant.water_level} "
                                     f"is too low (min 1)")
                elif plant.sunlight_hours < 2:
                    raise PlantError(f"Sunlight hours {plant.sunlight_hours} "
                                     f"is too low (min 2)")
                elif plant.sunlight_hours > 12:
                    raise PlantError(f"Sunlight hours {plant.sunlight_hours} "
                                     f"is too high (max 12)")
                else:
                    print(f"{plant.plant_name}: healthy "
                          f"(water: {plant.water_level}, "
                          f" sun: {plant.sunlight_hours})")
            except (WaterError, PlantError) as e:
                print(f"Error checking {plant.plant_name}: {e}")


def test_garden_management() -> None:
    print("=== Garden Management System ===")
    print()
    print("Adding plant to garden...")
    garden = GardenManager()
    try:
        garden.add_plant("tomato", 4, 8)
        garden.add_plant("lettuce", 14, 5)
        garden.add_plant("", 5, 5)
        print()
        garden.water_plants()
        print()
        garden.check_health()
        print()
        print("Testing error recovery...")
        garden.water_plants()
        print("System recovered and continuing...")
    except Exception as e:
        print(f"Caught Error: {e}")
    finally:
        print()
        print("Garden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
