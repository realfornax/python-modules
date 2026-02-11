import sys


def command_quest() -> None:
    print("=== Command Quest ===")
    args = len(sys.argv)
    if args == 1:
        print("No argument given!")
    print("Program name:", sys.argv[0])
    if args >= 2:
        print("Argument recivied:", args - 1)
        arg = 1
        while arg < args:
            print(f"Argument {arg}: {sys.argv[arg]}")
            arg += 1
    print("Total arguments:", args)


if __name__ == "__main__":
    command_quest()
