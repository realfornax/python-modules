from typing import Dict, Any
from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: str, durability: int,
                 effect: str) -> None:
        super().__init__(name, cost, rarity)
        if durability < 0:
            raise ValueError("Durability must be a positive number")
        self.durability = durability
        if effect is None:
            raise ValueError("Effect type is invalid")
        self.effect = effect

    def play(self, game_state: Dict) -> Dict[str, Any]:
        game_state['last_played_card'] = self.name
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': f"Permanent: {self.effect}"
        }

    def activate_ability(self) -> Dict[str, Any]:
        return {
            'artifact': self.name,
            'ability_activated': self.effect,
            'durability': self.durability
        }
