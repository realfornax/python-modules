import sys
import math


def lstsize(list: list) -> int:
    counter = 0
    for item in list:
        counter += 1
    return counter


def calulate_sqrt(t1: tuple, t2: tuple) -> float:
    return math.sqrt((t1[0] - t2[0])**2 + (t1[1]-t2[1])**2 + (t1[2]-t2[2])**2)


def unpacking_demonstration(position: tuple) -> None:
    x, y, z = position
    print()
    print("Unpacking demonstration:")
    print(f"Player at: x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")


def display_results(position: tuple) -> None:
    start = (0, 0, 0)
    print("Parsed coordinates:", position)
    distance = calulate_sqrt(start, position)
    print(f"Distance between {start} and {position}: {distance:.2f}")
    unpacking_demonstration(position)


def process_input(raw_input: list) -> None:
    if lstsize(raw_input) == 1:
        print(f"Parsing coordinates: \"{raw_input[0]}\"")
        items = raw_input[0].split(',')
    else:
        print(f"Parsing coordinates: \"{raw_input}\"")
        items = raw_input
    try:
        temp_list = []
        for item in items:
            temp_list += [int(item)]
        if lstsize(temp_list) != 3:
            raise ValueError("Expected 3 coordinates (x, y, z)")
        position = tuple(temp_list)
        display_results(position)
    except Exception as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: {e.args}")


def coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print()
    start = (0, 0, 0)
    args = sys.argv[1:]
    n_args = lstsize(args)
    if n_args == 0:
        position = (10, 20, 5)
        print("Position created:", position)
        dist = calulate_sqrt(start, position)
        print(f"Distance between {start} and {position}: {dist:.2f}")
        print()
        process_input(["3,4,0"])
        print()
        process_input(["abc,def,ghi"])
        print()
    elif n_args == 1:
        process_input(args)
    elif n_args == 3:
        process_input(args)
    else:
        print("Usage: ft_coordinate_system.py x y z")


if __name__ == "__main__":
    coordinate_system()
