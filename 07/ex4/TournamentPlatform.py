import random
from enum import Enum
from typing import Dict, List, Any
from ex4.TournamentCard import TournamentCard


class PlatformStatus(Enum):
    ACTIVE = "active"
    MAINTENANCE = "maintenance"
    OFFLINE = "offline"


class TournamentPlatform:
    def __init__(self) -> None:
        self.cards: Dict[str, TournamentCard] = {}
        self.matches_played = 0
        self.status = PlatformStatus.ACTIVE

    def register_card(self, card: TournamentCard) -> str:
        self.cards[card.card_id] = card
        return card.card_id

    def create_match(self, card1_id: str, card2_id: str) -> Dict[str, Any]:
        card1 = self.cards[card1_id]
        card2 = self.cards[card2_id]

        winner = random.choice([card1, card2])
        loser = card1 if winner == card2 else card2

        winner.update_wins(1)
        loser.update_losses(1)

        rating_change = 16
        winner.rating += rating_change
        loser.rating -= rating_change
        self.matches_played += 1

        return {
            'winner': winner.card_id,
            'loser': loser.card_id,
            'winner_rating': winner.rating,
            'loser_rating': loser.rating
        }

    def get_leaderboard(self) -> List[str]:
        def get_rating(card: TournamentCard) -> int:
            return card.rating

        sorted_cards = sorted(
            self.cards.values(),
            key=get_rating,
            reverse=True
        )

        leadboard: List[str] = []
        for i, card in enumerate(sorted_cards, 1):
            record = f"{card.wins}-{card.losses}"
            leadboard.append(
                f"{i}. {card.name} - Rating: {card.rating} ({record})"
            )
        return leadboard

    def generate_tournament_report(self) -> Dict[str, Any]:
        total_rtg = sum(card.rating for card in self.cards.values())
        count = len(self.cards)
        avg_rtg = int(total_rtg / count) if count > 0 else 0

        return {
            'total_cards': count,
            'matches_played': self.matches_played,
            'avg_rating': avg_rtg,
            'platform_status': self.status.value
        }
