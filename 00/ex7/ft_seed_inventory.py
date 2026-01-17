def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        unit = "packets availalble"
    elif unit == "grams":
        unit = "grams total"
    elif unit == "area":
        unit = "square meters"
    else:
        return print("Unknown unit type")
    print(f"{seed_type} seeds: {quantity} {unit}".capitalize())
