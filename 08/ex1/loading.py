import importlib
import matplotlib.pyplot as plt
import numpy as np


def required_lib() -> dict[str, str]:
    return {
        "pandas": "Data manipulation ready",
        "requests": "Network access ready",
        "matplotlib": "Visualization ready",
        "numpy": "Numerical computations ready"
    }


def main() -> None:
    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    required = required_lib()
    for lib, desc in required.items():
        try:
            name = importlib.import_module(lib)
            print(f"[OK] {name.__name__} ({name.__version__}) - {desc}")
        except ModuleNotFoundError as e:
            print("KO", e)
    print("\nAnalyzing Matrix data...")
    data = np.random.randn(1000)
    x = np.linspace(0, 10, 100)
    y = np.sin(x)

    plt.figure(figsize=(8, 6))
    plt.plot(x, y)
    plt.title("Matrix")
    plt.xlabel("X values")
    plt.ylabel("Y values")
    plt.savefig("test.png")


if __name__ == "__main__":
    main()
