class Plant:
    def __init__(self, name, height, aged):
        self.name = name
        self.height = height
        self.aged = aged
        self.old_height = height

    def grow(self):
        self.height += 1

    def age(self):
        self.grow()
        self.aged += 1

    def get_info(self):
        print(f"Growth this week: {self.height - self.old_height:+}cm")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    print("=== Day 1 ===")
    print(f"{rose.name}: {rose.height}cm, {rose.aged} days old")
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.aged} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.aged} days old")
    i = 0
    while i < 7:
        rose.age()
        sunflower.age()
        cactus.age()
        i += 1
    print("=== Day 7 ===")
    print(f"{rose.name}: {rose.height}cm, {rose.aged} days old")
    print(f"{sunflower.name}: {sunflower.height}cm, {sunflower.aged} days old")
    print(f"{cactus.name}: {cactus.height}cm, {cactus.aged} days old")
    rose.get_info()
    sunflower.get_info()
    cactus.get_info()
