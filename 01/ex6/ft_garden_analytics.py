class Plant:
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

    def get_info(self) -> str:
        return f"{self.name}: {self.height}cm"

    def grow(self) -> None:
        self.height += 1
        print(f"{self.name} grew 1cm")


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color

    def get_info(self) -> str:
        plant = super().get_info()
        return f"{plant}, {self.color} flowers (blooming)"


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int,
                 color: str, points: int) -> None:
        super().__init__(name, height, color)
        self.points = points

    def get_info(self):
        plant = super().get_info()
        return f"{plant}, Prize points: {self.points}"


class GardenManager:
    class GardenStatus:
        @staticmethod
        def calculate_statistics(plants: list) -> int:
            score = 0
            for plant in plants:
                score += plant.height
                if isinstance(plant, FloweringPlant):
                    score += 15
                if isinstance(plant, PrizeFlower):
                    score += plant.points
            return score
        calculate_statistics = staticmethod(calculate_statistics)

        def count_types(plants: list) -> str:
            regular, flower, prize = 0, 0, 0
            for plant in plants:
                if isinstance(plant, PrizeFlower):
                    prize += 1
                elif isinstance(plant, FloweringPlant):
                    flower += 1
                else:
                    regular += 1
            return f"{regular} regular, {flower} flowering, " \
                   f"{prize} prize flowers"
        count_types = staticmethod(count_types)

    def __init__(self) -> None:
        self.gardens = {}
        self.growth_tracker = 0

    def create_garden_network(cls, owner_list: list[str]) -> 'GardenManager':
        manager = cls()
        for name in owner_list:
            manager.gardens[name] = []
        return manager
    create_garden_network = classmethod(create_garden_network)

    def validate_plant(height: int) -> bool:
        return height >= 0
    validate_plant = staticmethod(validate_plant)

    def add_plant(self, owner: str, plant: Plant) -> None:
        if self.validate_plant(plant.height):
            self.gardens[owner] += [plant]
            print(f"Added {plant.name} to {owner}'s garden.")

    def grow_all(self, owner: str) -> None:
        print(f"{owner} is helping all plants grow...")
        for plant in self.gardens[owner]:
            plant.grow()
            self.growth_tracker += 1

    def get_summary(self, owner: str) -> int:
        print(f"=== {owner}'s Garden Report ===")
        print("Plants in garden:")
        plants = self.gardens[owner]
        for plant in plants:
            print(f"- {plant.get_info()}")

        print(f"Plant added: {len(plants)}, "
              f"Total growth: {self.growth_tracker}cm")
        print(f"Plant types: {self.GardenStatus.count_types(plants)}")
        return self.GardenStatus.calculate_statistics(plants)


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    print()
    manager = GardenManager.create_garden_network(["Alice", "Bob"])
    manager.add_plant("Alice", Plant("Oak Tree", 100))
    manager.add_plant("Alice", FloweringPlant("Rose", 25, "red"))
    manager.add_plant("Alice", PrizeFlower("Sunflower", 50, "yellow", 10))
    print()
    manager.grow_all("Alice")
    print()
    alice_score = manager.get_summary("Alice")
    print()
    manager.add_plant("Bob", Plant("Oak Tree", 52))
    manager.add_plant("Bob", FloweringPlant("Rose", 25, "red"))
    print()
    bob_score = manager.get_summary("Bob")
    print()
    print(f"Height validation test: {manager.validate_plant(5)}")
    print(f"Garden scores - Alice: "
          f"{alice_score}, Bob: {bob_score}")
    print(f"Total gardens managed: {len(manager.gardens)}")
