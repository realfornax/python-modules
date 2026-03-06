from typing import Dict, List, Any
from enum import Enum
from ex0.Card import Card


class EffectType(Enum):
    DAMAGE = "Deal 3 damage to target"
    MANA = "+1 mana per turn"


class SpellCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: str, effect_type: str) -> None:
        super().__init__(name, cost, rarity)
        if effect_type is None:
            raise ValueError("Effect type is invalid")
        self.effect_type = EffectType(effect_type).value

    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        game_state['last_card_played'] = self.name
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
