import sys
import os
import site


def main() -> None:
    package = site.getusersitepackages()
    python = sys.path
    system = os.path.abspath
    print("Package: ", package)
    print("Python: ", python)
    print("System: ", system)


if __name__ == "__main__":
    main()
