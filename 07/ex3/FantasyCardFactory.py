from typing import Dict, List, Any
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power == "dragon":
            return CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
        elif name_or_power == "goblin":
            return CreatureCard("Goblin Warrior", 2, "Common", 3, 2)
        raise ValueError("Error creating creature card")

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power == "bolt":
            return SpellCard(
                "Lightning Bolt", 3, "Common", "Deal 3 damage to target")
        elif name_or_power == "fireball":
            return SpellCard(
                "Fireball", 3, "Common", "Deal 3 damage to target")
        raise ValueError("Error creating spell card")

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power == "Mana Ring":
            return ArtifactCard("Mana Ring", 1, "Common", 5, "+1 mana")
        raise ValueError("Error creating artifact card")

    def create_themed_deck(self, size: int) -> Dict[str, Any]:
        return {
            'deck_size': size,
            'theme': 'Fantasy'
        }

    def get_supported_types(self) -> Dict[str, List[str]]:
        return {
            'creature': ['dragon', 'goblin'],
            'spell': ['fireball'],
            'artifact': ['mana_ring']
        }
