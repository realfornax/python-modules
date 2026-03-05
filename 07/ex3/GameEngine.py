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
        cards = [
            self.factory.create_creature("dragon"),
            self.factory.create_artifact("golbin"),
            self.factory.create_spell("mana_ring")
        ]
        self.hand.append(cards)

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy

    def simulate_turn(self) -> Dict[str, Any]:
        if not self.factory or not self.strategy:
            raise ValueError("Engine not configured")
        hand = [
            self.factory.create_creature("dragon"),
            self.factory.create_artifact("goblin"),
            self.factory.create_spell("fireball")
        ]
        battlefield = []
        self.cards_created += len(hand)
        self.turns_simulated += 1
        turn_result = self.strategy.execute_turn(hand, battlefield)
        self.total_damage += turn_result.get('damage_dealt', 0)
        return turn_result

    def get_engine_status(self) -> Dict[str, Any]:
        return {
            'turns_simulated': self.turns_simulated,
            'strategy_used': self.strategy.get_strategy_name(),
            'total_damage': self.total_damage,
            'cards_created': self.cards_created
        }
