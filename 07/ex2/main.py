from ex2.EliteCard import ELiteCard


def main() -> None:
    print("\n=== DataDeck Ability System ===\n")
    print("EliteCard capabilities:")
    arcane_warrior = ELiteCard("Arcane Warrior", 6, "Epic", 5, 5, 14)
    print(f"Card: {arcane_warrior.get_capabilities('Card')}")
    print(f"Combatablerd: {arcane_warrior.get_capabilities('Combatable')}")
    print(f"Magical: {arcane_warrior.get_capabilities('Magical')}\n")
    print("Playing Arcane Warrior (Elite Card):\n")
    print("Combat phase:")
    attack_result = arcane_warrior.attack('Enemy')
    defense_result = arcane_warrior.defend(5)
    print(f"Attack result: {attack_result}")
    print(f"Defense result: {defense_result}")
    print("\nMagic phase:")
    spell_cast = arcane_warrior.cast_spell("Fireball", ['Enemy1', 'Enemy2'])
    mana_channel = arcane_warrior.channel_mana(3)
    print(f"Spell cast: {spell_cast}")
    print(f"Mana channel: {mana_channel}")
    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    try:
        main()
        # cap = [m for m in dir(ELiteCard) if not m.startswith("_")]
        # print(cap)
    except Exception as e:
        print(e)
