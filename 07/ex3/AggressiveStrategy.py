from typing import Dict, List, Any
from enum import Enum
from ex3.GameStrategy import GameStrategy


class AttackType(Enum):
    ATTACK = "attack"
    DEFENSE = "defense"


class AggressiveSrategy(GameStrategy):
    def execute_turn(self, hand: List[Any],
                     battlefield: List[Any]) -> Dict[str, Any]:
        mana_pool = 5
        cards_played = []
        mana_used = 0
        damage_dealt = 0

        for unit in battlefield:
            damage_dealt += getattr(unit, AttackType.ATTACK.value, 0)

        def get_cost(card):
            return card.cost

        sorted_hand = sorted(hand, key=get_cost)

        for card in sorted_hand:
            if mana_used + card.cost <= mana_pool:
                cards_played.append(card.name)
                mana_used += card.cost
                if hasattr(card, AttackType.ATTACK.value):
                    damage_dealt += card.attack
                elif "Fireball" in card.name or "Lightning Bolt" in card.name:
                    damage_dealt += 3

        targets = self.prioritize_targets(['Enemy Player'])
        return {
            'cards_played': cards_played,
            'mana_used': mana_used,
            'targets_attacked': targets,
            'damage_dealt': damage_dealt
        }

    def get_strategy_name(self) -> str:
        return "AggresiveStrategy"

    def prioritize_targets(self,
                           available_targets: List[Any]) -> List[Any]:
        primary = []
        secondary = []
        for target in available_targets:
            if "Enemy Player" in target:
                primary.append(target)
            else:
                secondary.append(target)
        return primary + secondary
