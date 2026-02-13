import sys


def ft_find(inventory: dict) -> dict:
    if not inventory:
        return {
            "max": [None, 0],
            "min": [None, 0]
        }
    max_k = min_k = None
    max_v = min_v = None
    for key, value in inventory.items():
        amount = value['amount']
        if max_k is None:
            max_k = min_k = key
            max_v = min_v = amount
        else:
            if amount > max_v:
                max_k, max_v = key, amount
            if amount < min_v:
                min_k, min_v = key, amount
    return {
        "max": [max_k, max_v],
        "min": [min_k, min_v]
    }


def inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    print()
    if len(sys.argv) == 1:
        print("Usage: ft_inventory_system.py item(str):quantity(int)")
        return
    inventory = dict()
    args = sys.argv[1:]
    try:
        for arg in args:
            key, value = arg.split(':')
            if int(value) <= 0:
                raise ValueError("Positive numbers only")
            inventory.update({key: {"amount": int(value), "level": 4}})
        total_items = 0
        for value in inventory.values():
            total_items += value['amount']
        print("Total items in inventory:", total_items)
        print("Unique item types:", len(inventory))

        print("\n=== Current Inventory ===")
        for key, value in inventory.items():
            amount = value['amount']
            if total_items > 0:
                percent = (amount / total_items) * 100
            else:
                percent = 0.0
            unit = "unit" if amount == 1 else "units"
            print(f"{key}: {amount} {unit} ({percent:.1f}%)")

        print("\n=== Inventory Statistics ===")
        find = ft_find(inventory)
        max_k, max_v = find['max']
        min_k, min_v = find['min']
        max_unit = "unit" if max_v == 1 else "units"
        min_unit = "unit" if min_v == 1 else "units"
        print(f"Most abundant: {max_k} ({max_v} {max_unit})")
        print(f"Least abundant: {min_k} ({min_v} {min_unit})")

        print("\n=== Item Categories ===")
        categories = {
            "abundant": dict(),
            "moderate": dict(),
            "scarce": dict()
        }
        for key, value in inventory.items():
            amount = value['amount']
            if amount > 9:
                categories['abundant'].update({key: amount})
            elif 4 < amount <= 9:
                categories['moderate'].update({key: amount})
            else:
                categories['scarce'].update({key: amount})
        print("Abundant:", categories['abundant'])
        print("Moderate:", categories['moderate'])
        print("Scarce:", categories['scarce'])

        print("\n=== Management Suggestions ===")
        restock = []
        for key, value in inventory.items():
            if value['amount'] <= 1:
                restock += [key]
        print("Restock needed:", restock)

        print("\n=== Dictionary Properties Demo ===")
        dict_keys = []
        dict_values = []
        for key, value in inventory.items():
            dict_keys += [key]
            dict_values += [value['amount']]
        lookup_item = 'sword'
        is_present = lookup_item in inventory
        print("Dictionary keys:", dict_keys)
        print("Dictionary values:", dict_values)
        print(f"Sample lookup - '{lookup_item}' in inventory: {is_present}")

    except Exception as e:
        print("Error:", e)
        print("Usage: ft_inventory_system.py item(str):quantity(int)")


if __name__ == "__main__":
    inventory_system()
