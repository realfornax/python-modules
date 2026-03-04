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
        self.name = name
        self.cost = cost
        self.rarity = Rarity(rarity).value

    @abstractmethod
    def play(self, game_state: Dict) -> Dict[str, Any]:
        pass

    def get_card_info(self) -> Dict:
        return {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity
        }

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost
