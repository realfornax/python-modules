import sys

def coordinate_systen() -> None:
    print("=== Game Coordinate System ===")
    print()
    position = (10, 20, 5)
    start = (0, 0, 0)
    print("Position created:", position)
    print(f"Distance between {start} and {position}: ")
    print()
    coordinate = "3,4,0".split(",")
    print("Pasing coordinates:", coordinate)


if __name__ == "__main__":
    coordinate_systen()
