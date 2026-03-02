from typing import Dict, List, Any


class AggressiveSrategy:
    def execute_turn(self, hand: List[str],
                     battlefield: List[str]) -> Dict:
        pass

    def get_strategy_name(self) -> str:
        return "AggresiveStrategy"

    def prioritize_targets(self, available_targets: List) -> List:
        if "Enemy Player" in available_targets:
            
