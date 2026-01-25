class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color


class PrizeFLower(FloweringPlant):
    def __init__(self, name: str, height: int, age: int,
                 color: str, points: int) -> None:
        super().__init__(name, height, age, color)
        self.points = points

class GardenManager:
    class GardenStatus:
        # def calculate_statistics(self, plant: list) -> None:
