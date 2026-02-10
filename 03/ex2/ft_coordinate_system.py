import sys
import math


def lstsize(list: list) -> int:
    counter = 0
    for item in list:
        counter += 1
    return counter


def calulate_sqrt(t1: tuple, t2: tuple) -> float:
    return math.sqrt((t1[0] - t2[0])**2 + (t1[1]-t2[1])**2 + (t1[2]-t2[2])**2)


def coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print()
    start = (0, 0, 0)
    if lstsize(sys.argv) == 1:
        position = (10, 20, 5)
        print("Position created:", position)
        distance = calulate_sqrt(start, position)
        print(f"Distance between {start} and {position}: {distance:.2f}")
        print()
        try:
            good_cord = "3,4,0"
            print(f"Parsing coordinates: \"{good_cord}\"")
            items = good_cord.split(',')
            temp_list = []
            for item in items:
                temp_list.append([int(item)])
            position = tuple(temp_list)
            print("Parsed coordinates:", position)
            distance = calulate_sqrt(start, position)
            print(f"Distance between {start} and {position}: {distance:.2f}")
        except Exception as e:
            print(e)
        print()
        try:
            bad_cord = "abc,def,ghi"
            print(f"Parsing coordinates: \"{bad_cord}\"")
            items = bad_cord.split(',')
            temp_list = []
            for item in items:
                temp_list += [int(item)]
            position = tuple(temp_list)
            print("Parsed coordinates:", position)
            distance = calulate_sqrt(start, position)
            print(f"Distance between {start} and {position}: {distance:.2f}")
        except Exception as e:
            print("Error parsing coordinates:", e)
            print("Error details - Type: Value Error, Args:", e.args)
        print()
        print("Unpacking demonstration:")
        x, y, z = position
        print(f"Player at: x={x}, y={y}, z={z}")
        print(f"Coordinates: X={x}, Y={y}, Z={z}")
    elif lstsize(sys.argv) == 2:
        try:
            arg = sys.argv[1]
            print(f"Parsing coordinates: \"{arg}\"")
            items = arg.split(',')
            temp_list = []
            for item in items:
                temp_list += [int(item)]
            position = tuple(temp_list)
            print("Parsed coordinates:", position)
            distance = calulate_sqrt(start, position)
            print(f"Distance between {start} and {position}: {distance:.2f}")
            print("Unpacking demonstration:")
            x, y, z = position
            print(f"Player at: x={x}, y={y}, z={z}")
            print(f"Coordinates: X={x}, Y={y}, Z={z}")
        except Exception as e:
            print("Error parsing coordinates:", e)
            print("Error details - Type: Value Error, Args:", e.args)
    elif lstsize(sys.argv) == 4:
        try:
            arg = sys.argv[1:]
            print(f"Parsing coordinates: \"{arg}\"")
            temp_list = []
            for item in arg:
                temp_list += [int(item)]
            position = tuple(temp_list)
            print("Parsed coordinates:", position)
            distance = calulate_sqrt(start, position)
            print(f"Distance between {start} and {position}: {distance:.2f}")
            print()
            print("Unpacking demonstration:")
            x, y, z = position
            print(f"Player at: x={x}, y={y}, z={z}")
            print(f"Coordinates: X={x}, Y={y}, Z={z}")
        except Exception as e:
            print("Error parsing coordinates:", e)
            print("Error details - Type: Value Error, Args:", e.args)
    else:
        print("Usage: ft_coordinate_system.py x y z")
    print()


if __name__ == "__main__":
    coordinate_system()
