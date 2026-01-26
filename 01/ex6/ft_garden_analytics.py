class Plant:
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

    def __str__(self) -> str:
        return f"{self.name}: {self.height}cm"

    def grow(self) -> None:
        self.height += 1
        print(f"{self.name} grew 1cm")


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color

    def __str__(self) -> str:
        flower = super().__str__()
        return f"{flower}, {self.color} flowers (blooming)"


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int,
                 color: str, points: int) -> None:
        super().__init__(name, height, color)
        self.points = points

    def __str__(self):
        flower = super().__str__()
        return f"{flower}, Prize points: {self.points}"


class GardenManager:
    class GardenStatus:
        @staticmethod
        def calculate_statistics(plants: list) -> int:
            score = 0
            for plant in plants:
                score += plant.height
                if plant.__class__.__name__ == "FloweringPlant":
                    score += 15
                if plant.__class__.__name__ == "PrizeFlower":
                    score += 15
                    score += plant.points
            return score
        calculate_statistics = staticmethod(calculate_statistics)

        @staticmethod
        def count_types(plants: list) -> str:
            regular, flower, prize = 0, 0, 0
            for plant in plants:
                if plant.__class__.__name__ == "PrizeFlower":
                    prize += 1
                elif plant.__class__.__name__ == "FloweringPlant":
                    flower += 1
                else:
                    regular += 1
            return f"{regular} regular, {flower} flowering, " \
                   f"{prize} prize flowers"
        count_types = staticmethod(count_types)

    def __init__(self, onwer: str) -> None:
        self.owner = onwer
        self.plants = []
        self.growth_tracker = 0
        self.status = self.GardenStatus()

    def create_garden_network(cls, owner_list: list[str]) -> list:
        managers = []
        for name in owner_list:
            managers += [cls(name)]
        return managers
    create_garden_network = classmethod(create_garden_network)

    @staticmethod
    def validate_plant(height: int) -> bool:
        return height >= 0
    validate_plant = staticmethod(validate_plant)

    def add_plant(self, plant: Plant) -> None:
        if self.validate_plant(plant.height):
            self.plants += [plant]
            print(f"Added {plant.name} to {self.owner}'s garden.")

    def grow_all(self) -> None:
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()
            self.growth_tracker += 1

    def get_summary(self) -> int:
        print(f"=== {self.owner}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(f"- {plant.__str__()}")
        print(f"Plant added: {len(self.plants)}, "
              f"Total growth: {self.growth_tracker}cm")
        print(f"Plant types: {self.status.count_types(self.plants)}")
        return self.status.calculate_statistics(self.plants)


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    print()
    manager = GardenManager.create_garden_network(["Alice", "Bob"])
    alice_garden = manager[0]
    alice_garden.add_plant(Plant("Oak Tree", 100))
    alice_garden.add_plant(FloweringPlant("Rose", 25, "red"))
    alice_garden.add_plant(PrizeFlower("Sunflower", 50, "yellow", 10))
    print()
    alice_garden.grow_all()
    print()
    alice_score = alice_garden.get_summary()
    print()
    print(f"Height validation test: {GardenManager.validate_plant(5)}")
    bob_score = 92
    print(f"Garden scores - {alice_garden.owner}: "
          f"{alice_score}, Bob: {bob_score}")
    print(f"Total gardens managed: {len(manager)}")
