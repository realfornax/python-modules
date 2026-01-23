class SecurePlant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def set_height(self, height: int) -> None:
        if height > 0:
            self._height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")

    def set_age(self, age: int) -> None:
        if age > 0:
            self._age = age
            print(f"Age updated: {age} days [OK]")
        else:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")

    def get_height(self) -> None:
        print(f"{self._height}")

    def get_age(self) -> None:
        print(f"{self._age}")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant_list = [
        SecurePlant("Rose", 10, 30)
    ]
    for x in plant_list:
        print(f"Plant created: {x.name}")
        x.set_height(5)
        x.set_age(5)
