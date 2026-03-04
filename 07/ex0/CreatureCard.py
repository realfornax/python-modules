from ex0.Card import Card


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        if attack > 0:
            self.attack = attack
        else:
            raise ValueError("Attack must be a positive number")
        if health > 0:
            self.health = health
        else:
            raise ValueError("Health must be a posivite number")

    def play(self, game_state: dict) -> dict:
        current_turn = game_state.get("turn", 1)
        active_player = game_state.get("player", "Player 1")
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': 'Creature summoned to battlefield',
            'turn': current_turn,
            'caster': active_player
        }

    def attack_target(self, target: str) -> dict:
        return {
            'attacker': self.name,
            'target': target,
            'damage_dealt': self.attack,
            'combat_resolved': True
        }

    def get_card_info(self) -> dict:
        return {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity,
            'type': 'Creature',
            'attack': self.attack,
            'health': self.health
        }
