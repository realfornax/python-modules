from Card import Card


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 health: int, attack: int):
        super().__init__(name, cost, rarity)
        self.health = health
        self.attack = attack
