import random
from typing import Dict, Any
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard


class Deck:
    def __init__(self) -> None:
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for i, card in enumerate(self.cards):
            if card.name == card_name:
                self.cards.pop(i)
                return True
        return False

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        if self.cards:
            return self.cards.pop()
        raise IndexError("Cannot draw from an invalid card")

    def get_deck_status(self) -> Dict[str, Any]:
        total_cards = len(self.cards)
        creatures = sum(
            1 for card in self.cards
            if isinstance(card, CreatureCard)
        )
        spells = sum(
            1 for card in self.cards
            if isinstance(card, SpellCard)
        )
        artifacts = sum(
            1 for card in self.cards
            if isinstance(card, ArtifactCard)
        )
        avg_cost = sum(
            card.cost
            for card in self.cards
        ) / total_cards if total_cards > 0 else 0.0
        return {
            'total_cards': total_cards,
            'creatures': creatures,
            'spells': spells,
            'artifacts': artifacts,
            'avg_cost': float(f"{avg_cost:.1f}")
        }
