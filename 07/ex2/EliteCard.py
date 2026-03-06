import random
from typing import Dict, List, Any
from enum import Enum
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class CombatType(Enum):
    MELEE = "melee"


class ELiteCard(Card, Combatable, Magical):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack_power: int, defense: int, mana: int) -> None:
        super().__init__(name, cost, rarity)
        if attack_power < 0:
            raise ValueError("Attack power must be a positive integer")
        self.attack_power = attack_power
        if defense < 0:
            raise ValueError("Defense must be a positive integer")
        self.defense = defense
        if mana < 0:
            raise ValueError("Mana must be a positive integer")
        self.mana = mana
        self.combat_type = CombatType.MELEE

    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
        super().play(game_state)
        return {
            'card_played': self.name,
            'effect': 'Elite unit deployed'
        }

    def attack(self, target: str) -> Dict[str, Any]:
        return {
            'attacker': self.name,
            'target': target,
            'damage': self.attack_power,
            'combat_type': self.combat_type.value
        }

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        damage_blocked = random.randint(1, self.defense)
        damage_taken = max(0, incoming_damage - damage_blocked)
        return {
            'defender': self.name,
            'damage_blocked': damage_blocked,
            'damage_taken': damage_taken,
            'still_alive': self.defense > damage_taken
        }

    def get_combat_stats(self) -> Dict[str, Any]:
        return {
            'attack': self.attack_power,
            'defense': self.defense
        }

    def cast_spell(self, spell_name: str,
                   targets: List[str]) -> Dict[str, Any]:
        mana_cost = random.randint(1, 4) * len(targets)
        if mana_cost > self.mana:
            raise ValueError("Not enough mana!")
        self.mana -= mana_cost
        return {
            'caster': self.name,
            'spell': spell_name,
            'targets': targets,
            'mana_used': mana_cost
        }

    def channel_mana(self, amount: int) -> Dict[str, Any]:
        self.mana += amount
        return {
            'chaneled': amount,
            'total_mana': self.mana
        }

    def get_magic_stats(self) -> Dict[str, Any]:
        return {
            'mana': self.mana
        }

    def get_capabilities(self, name: str) -> List[str]:
        if name == "Card":
            return [m for m in dir(Card) if not m.startswith("_")]
        elif name == "Combatable":
            return [m for m in dir(Combatable) if not m.startswith("_")]
        elif name == "Magical":
            return [m for m in dir(Magical) if not m.startswith("_")]
        else:
            return ['None']
