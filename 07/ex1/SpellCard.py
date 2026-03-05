from typing import Dict, List, Any
from ex0.Card import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: str, effect_type: str) -> None:
        super().__init__(name, cost, rarity)
        if effect_type is not None:
            self.effect_type = effect_type
        else:
            raise ValueError("Effect type is invalid")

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
