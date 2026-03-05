from typing import Dict, Any
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int, rarity: str,
                 card_id: str, initial_rating: int) -> None:
        super().__init__(name, cost, rarity)
        self.card_id = card_id
        self.rating = initial_rating
        self.wins = 0
        self.losses = 0

    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        game_state['last_played_card'] = self.name
        return {
            "action": "play",
            "card": self.name
        }

    def attack(self, target: Any) -> Dict[str, Any]:
        return {
            "action": "attack",
            "attacker": self.name,
            "target": target
        }

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        return {
            "action": "defend",
            "card": self.name,
            "damage_taken": incoming_damage
        }

    def get_combat_stats(self) -> Dict[str, Any]:
        return {
            "attack": 5,
            "health": 5
        }

    def calculate_rating(self) -> int:
        self.rating = self.rating + (self.wins * 16) - (self.losses * 16)
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.wins += wins

    def update_losses(self, losses: int) -> None:
        self.losses += losses

    def get_rank_info(self) -> Dict[str, Any]:
        return {
            "rating": self.rating,
            "wins": self.wins,
            "losses": self.losses
        }

    def get_tournament_stats(self) -> Dict[str, Any]:
        return {
            "id": self.card_id,
            "rating": self.rating,
            "record": f"{self.wins}-{self.losses}"
        }

    def get_info(self) -> str:
        return (
            f"{self.name} (ID: {self.card_id}):\n"
            f"- Interfaces: [Card, Combatable, Rankable]\n"
            f"- Rating: {self.rating}\n"
            f"- Record: {self.wins}-{self.losses}"
        )
