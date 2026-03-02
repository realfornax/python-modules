from ex2.EliteCard import ELiteCard


def main() -> None:
    print("\n=== DataDeck Ability System ===\n")
    print("EliteCard capabilities:")
    print("Card: ['play', 'get_card_info', 'is_playable']")
    print("Combatable: ['attack', 'defend', 'get_combat_stats']")
    print("Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']\n")
    arcane_warrior = ELiteCard("Arcane Warrior", 6, "Epic", 5, 5, 4)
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
    main()
