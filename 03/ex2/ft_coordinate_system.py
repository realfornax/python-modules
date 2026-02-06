import sys
import math


def lstsize(list: list) -> int:
    counter = 0
    for item in list:
        counter += 1
    return counter


def coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print()
    position = (10, 20, 5)
    x1, y1, z1 = position
    start = (0, 0, 0)
    x2, y2, z2 = start
    print("Position created:", position)
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance between {start} and {position}: {distance:.2f}")
    print()
    coordinate = sys.argv[1]
    print(f"Parsing coordinates: \"{coordinate}\"")
    print("Parsed coordinates:")


if __name__ == "__main__":
    coordinate_system()
