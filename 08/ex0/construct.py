from sys import prefix, base_prefix, executable
from os.path import basename
from os import environ
from site import getsitepackages


def main() -> None:
    if (base_prefix == prefix):
        print("\nMATRIX STATUS: You're still plugged in\n")
        print("Current Python:", executable)
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install")
        print("\nTo enter the construct, run")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env")
        print("Scripts")
        print("activate\t# On Windows")
        print("\nThen run this program again.")
    else:
        print("\nMATRIX STATUS: Welcome to the construct\n")
        print("Current Python:", executable)
        print("Virtual Environment:", basename(prefix))
        print("ENvironment Path:", environ.get('VIRTUAL_ENV'))
        print("\nSUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.")
        print("\nPackage installation path:")
        print(getsitepackages()[0])


if __name__ == "__main__":
    main()
