from sys import argv


def ft_find(inventory: dict) -> dict:
    max_k = min_k = None
    max_v = min_v = None
    for k, v in inventory.items():
        if max_k is None:
            max_k, max_v = k, v
            min_k, min_v = k, v
        else:
            if v > max_v:
                max_k, max_v = k, v
            if v < min_v:
                min_k, min_v = k, v
    return {
        "max": [max_k, max_v],
        "min": [min_k, min_v]
    }


def inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    print()
    if len(argv) == 1:
        print("Usage: ft_inventory_system.py item(str):quantity(int)")
    else:
        inventory = dict()
        args = argv[1:]
        try:
            for arg in args:
                key, value = arg.split(':')
                inventory.update({key: int(value)})
            total_items = 0
            for value in inventory.values():
                total_items += value
            print("Total items in inventory:", total_items)
            print("Unique item types:", len(inventory))
            print("\n=== Current Inventory ===")
            for key, value in inventory.items():
                if total_items > 0:
                    percent = (value / total_items) * 100
                else:
                    percent = 0.0
                print(f"{key}: {value} units ({percent:.1f}%)")
            print("\n=== Inventory Statistics ===")
            max_min = ft_find(inventory)
            max_e = max_min.get("max")
            min_e = max_min.get("min")
            print(f"Most abundant: {max_e[0]}, ({max_e[1]} units)")
            print(f"Least abundant: {min_e[0]} ({min_e[1]} units)")
            print("\n=== Item Categories ===")
            moderate = dict()
            scarce = dict()
            for key, value in inventory.items():
                if value > 4:
                    moderate.update({key: value})
                else:
                    scarce.update({key: value})
            print("Moderate:", moderate)
            print("Scarce:", scarce)
            print("\n=== Management Suggestions ===")
            restock = []
            for key, value in inventory.items():
                if value == 1 or value == 0:
                    restock.append(key)
            print("Restock needed:", restock)
            print("\n=== Dictionary Properties Demo ===")
            dict_keys = []
            dict_values = []
            for key, value in inventory.items():
                dict_keys.append(key)
                dict_values.append(value)
            print("Dictionary keys:", dict_keys)
            print("Dictionary keys:", dict_values)
        except Exception as e:
            print("Error:", e)
            print("Usage: ft_inventory_system.py item(str):quantity(int)")


if __name__ == "__main__":
    inventory_system()
