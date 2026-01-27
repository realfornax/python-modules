class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int,
                 color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beatifully!")


class Tree(Plant):
    def __init__(self, name: str, height: int,
                 age: int, trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        height = self.height / 100
        square = 3.14 * (height ** 2)
        print(f"{self.name} provides {square:.0f} square metters of shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    flower_list = [
        Flower("Rose", 25, 30, "red"),
        Flower("Sunflower", 80, 45, "yellow")
    ]
    print()
    for plant in flower_list:
        print(f"{plant.name} (Flower): "
              f"{plant.height}cm, {plant.age} days, {plant.color} color")
        plant.bloom()
    tree_list = [
        Tree("Oak", 500, 1825, 50),
        Tree("Teak", 300, 2305, 46)
    ]
    print()
    for plant in tree_list:
        print(f"{plant.name} (Tree): "
              f"{plant.height}cm, {plant.age} days, "
              f"{plant.trunk_diameter}cm diameter")
        plant.produce_shade()
    print()
    vegetable_list = [
        Vegetable("Tomato", 80, 90, "summer", "C"),
        Vegetable("Potato", 65, 126, "winter", "D"),
    ]
    for plant in vegetable_list:
        print(f"{plant.name} (Vegetable): "
              f"{plant.height}cm, {plant.age} days, "
              f"{plant.harvest_season} harvest")
        print(f"{plant.name} is rich in vitamin {plant.nutritional_value}")
