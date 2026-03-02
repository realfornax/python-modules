from enum import Enum
from typing import Dict, List, Any
from ex0.Card import Card


class Rarity(str, Enum):
    COMMON = "Common"
    RARE = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"


class SpellCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: str, effect_type: str) -> None:
        rarities = [rare.value for rare in Rarity]
        if rarity not in rarities:
            raise ValueError("Invalid rarity.")
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': self.effect_type
        }

    def revolve_effect(self, targets: List[str]) -> Dict[str, Any]:
        return {
            'spell': self.name,
            'effect_applied': self.effect_type,
            'targets': targets
        }
