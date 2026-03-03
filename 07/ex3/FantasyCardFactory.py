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
        return CreatureCard("Goblin Warrior", 2, "Common", 3, 2)

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        return SpellCard("Lightning Bolt", 3, "Common", "Deal 3 damage")

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        return ArtifactCard("Mana Ring", 1, "Common", 5, "+1 mana")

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
