from abc import ABC, abstractmethod
from typing import Dict, Any


class Rankable(ABC):
    @abstractmethod
    def calculate_rating(self) -> int:
        pass
    calculate_rating = abstractmethod(calculate_rating)

    @abstractmethod
    def update_wins(self, wins: int) -> None:
        pass
    update_wins = abstractmethod(update_wins)

    @abstractmethod
    def update_losses(self, losses: int) -> None:
        pass
    update_losses = abstractmethod(update_losses)

    @abstractmethod
    def get_rank_info(self) -> Dict[str, Any]:
        pass
    get_rank_info = abstractmethod(get_rank_info)
