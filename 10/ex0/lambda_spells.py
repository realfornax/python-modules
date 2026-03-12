def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    sorted_list = sorted(
        artifacts, key=lambda power: power['power'], reverse=True
    )
    return sorted_list


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    filter_list = filter(
        lambda power: power['power'] >= min_power, mages
    )
    return filter_list


def spell_transformer(spells: list[str]) -> list[str]:
    map_list = map(
        lambda name: '* ' + str(name) + ' *', spells
    )
    return map_list


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(
        mages, lambda power: power['power']
    )
    min_power = min(
        mages, lambda power: power['power']
    )
    map_power = map(
        lambda power: power['power'], mages
    )
    avg_power = sum(map_power)
    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg_power
    }


def main() -> None:
    print("\nTesting artifact sorter...")
    artifact_list = [
        {"name": "Fire Staff", "power": 92, "element": "fireball"},
        {"name": "Crystal Orb", "power": 85, "element": "heal"}
    ]
    sorter = artifact_sorter(artifact_list)
    print(
        f"{sorter[0]['name']} ({sorter[0]['power']} power) comes before "
        f"{sorter[1]['name']} ({sorter[1]['power']} power)")
    print("\nTesting spell transformer...")
    spell_list = ["fireball", "heal", "shield"]
    transformer = spell_transformer(spell_list)
    for element in transformer:
        print(element, end=" ")
    print()


if __name__ == "__main__":
    main()
