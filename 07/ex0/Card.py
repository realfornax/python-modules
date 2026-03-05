from typing import Dict, Any
from enum import Enum
from abc import ABC, abstractmethod


class Rarity(str, Enum):
    COMMON = "Common"
    RARE = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str) -> None:
        if name is not None:
            self.name = name
        else:
            raise ValueError("Name is invalid")
        if cost > 0:
            self.cost = cost
        else:
            raise ValueError("Cost must be a positive number")
        self.rarity = Rarity(rarity).value

    def play(self, game_state: Dict) -> Dict[str, Any]:
        pass
    play = abstractmethod(play)

    def get_card_info(self) -> Dict:
        return {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity
        }

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost
