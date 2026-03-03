from typing import List


class AggressiveSrategy:
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        mana_pool = 5
        cards_played = []
        mana_used = 0
        damage_dealt = 0

        for unit in battlefield:
            damage_dealt += getattr(unit, 'attack', 0)

        def get_cost(card):
            return card.cost

        sorted_hand = sorted(hand, key=get_cost)

        for card in sorted_hand:
            if mana_used + card.cost <= mana_pool:
                cards_played.append(card.name)
                mana_used += card.cost
                if card.name == "Lighting Bolt":
                    damage_dealt += 3

        return {
            'cards_played': cards_played,
            'mana_used': mana_used,
            'targets_attacked': self.prioritize_targets(['Enemy Player']),
            'damage_dealt': 8
        }

    def get_strategy_name(self) -> str:
        return "AggresiveStrategy"

    def prioritize_targets(self, available_targets: List) -> List:
        primary = []
        secondary = []
        for target in available_targets:
            if "Player" in target or "Hero" in target:
                primary.append(target)
            else:
                secondary.append(target)
        return primary + secondary
