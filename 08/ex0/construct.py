import sys
import os
import site


def main() -> None:
    base_prefix = sys.base_prefix
    prefix = sys.prefix
    if (base_prefix == prefix):
        print("\nMATRIX STATUS: You're still plugged in\n")
        print("Current Python:", prefix)
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install")
    else:
        print("\nMATRIX STATUS: Welcome to the construct\n")
        print("Current Python:", prefix)
        print("Virtual Environment: folder")
        print("ENvironment Path:", prefix)


if __name__ == "__main__":
    main()
