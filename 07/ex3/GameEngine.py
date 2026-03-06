from typing import Dict, Any
from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def __init__(self) -> None:
        self.factory: CardFactory | None = None
        self.strategy: Any = None
        self.turns_simulated = 0
        self.total_damage = 0
        self.cards_created = 0
        self.hand = []

    def create_hand(self):
        if not self.factory:
            raise ValueError("Engine not configured")

        self.hand = [
            self.factory.create_creature("dragon"),
            self.factory.create_creature("goblin"),
            self.factory.create_spell("bolt")
        ]

    def get_hand_display(self) -> str:
        cards_info = [f"{card.name} ({card.cost})" for card in self.hand]
        return f"[{', '.join(cards_info)}]"

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy

    def simulate_turn(self) -> Dict[str, Any]:
        if not self.factory or not self.strategy:
            raise ValueError("Engine not configured")

        if not self.hand:
            self.create_hand()

        battlefield = []
        self.cards_created += len(self.hand)
        self.turns_simulated += 1
        turn_result = self.strategy.execute_turn(self.hand, battlefield)
        self.total_damage += turn_result.get('damage_dealt', 0)

        return turn_result

    def get_engine_status(self) -> Dict[str, Any]:
        return {
            'turns_simulated': self.turns_simulated,
            'strategy_used': self.strategy.get_strategy_name(),
            'total_damage': self.total_damage,
            'cards_created': self.cards_created
        }
