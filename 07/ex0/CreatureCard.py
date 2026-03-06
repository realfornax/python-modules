from tpying import Dict, Any
from ex0.Card import Card


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        if attack < 0:
            raise ValueError("Attack must be a positive number")
        self.attack = attack
        if health < 0:
            raise ValueError("Health must be a posivite number")
        self.health = health

    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        game_state['last_card_playerd'] = self.name
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': 'Creature summoned to battlefield',
        }

    def attack_target(self, target: str) -> Dict[str, Any]:
        return {
            'attacker': self.name,
            'target': target,
            'damage_dealt': self.attack,
            'combat_resolved': True
        }

    def get_card_info(self) -> Dict[str, Any]:
        return {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity,
            'type': 'Creature',
            'attack': self.attack,
            'health': self.health
        }
