class Plant:
    def __init__(self, name: str, height: int, day: int) -> None:
        self.name = name
        self.height = height
        self.day = day
        self.old_height = height

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.day += 1

    def get_info(self) -> None:
        print(f"Growth this week: {self.height - self.old_height:+}cm")


if __name__ == "__main__":
    plant_list = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120)
    ]
    print("=== Day 1 ===")
    for plant in plant_list:
        print(f"{plant.name}: {plant.height}cm, {plant.day} days old")
    for day in range(6):
        for plant in plant_list:
            plant.age()
            plant.grow()
    print("=== Day 7 ===")
    for plant in plant_list:
        print(f"{plant.name}: {plant.height}cm, {plant.day} days old")
        plant.get_info()
