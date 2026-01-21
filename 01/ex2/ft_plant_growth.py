class Plant:
    def __init__(self, name: str, height: int, aged: int) -> None:
        self.name = name
        self.height = height
        self.aged = aged
        self.old_height = height

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.aged += 1

    def get_info(self) -> None:
        print(f"Growth this week: {self.height - self.old_height:+}cm")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    print("=== Day 1 ===")
    print(f"{rose.name}: {rose.height}cm, {rose.aged} days old")
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.aged} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.aged} days old")
    for x in range(6):
        rose.age()
        rose.grow()
        sunflower.age()
        sunflower.grow()
        cactus.age()
        cactus.grow()
    print("=== Day 7 ===")
    print(f"{rose.name}: {rose.height}cm, {rose.aged} days old")
    rose.get_info()
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.aged} days old")
    sunflower.get_info()
    print(f"{cactus.name}: {cactus.height}cm, {cactus.aged} days old")
    cactus.get_info()
