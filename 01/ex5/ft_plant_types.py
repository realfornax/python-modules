class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(self, color: str) -> None:
        super().__init__(self.name, self.height, self.age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beatifully!")


class Tree(Plant):
    def __init__(self, trunk_diameter: str) -> None:
        super().__init__(self.name, self.height, self.age)
        self.trunk_diameter = trunk_diameter

    def produce_shae(self) -> None:
        print(f"{self.name} provides 78 square metters of shade")


class Vegetable(Plant):
    def __init__(self, harvest_season: str, nutritional_value: str) -> None:
        super().__init__(self.name, self.height, self.age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


if __name__ == "__main__":
    rose = Flower("Rose", 25, 30)
    print(f"{rose.name} (Flower): {rose.height}cm {rose.age} days, red color")
