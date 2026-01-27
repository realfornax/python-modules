class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


if __name__ == "__main__":
    print("=== Plant Factory Output ===")

    plant_list = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Cactus", 5, 90),
        Plant("Sunflower", 80, 45),
        Plant("Fern", 15, 120)
    ]
    total = 0
    for plant in plant_list:
        print(f"Created: {plant.name} ({plant.height}cm, {plant.age} days)")
        total += 1
    print()
    print("Total plants created:", total)
