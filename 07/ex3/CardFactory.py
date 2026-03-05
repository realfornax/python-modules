from typing import Dict
from abc import ABC, abstractmethod
from ex0.Card import Card


class CardFactory(ABC):
    @abstractmethod
    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        pass
    create_creature = abstractmethod(create_creature)

    @abstractmethod
    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        pass
    create_spell = abstractmethod(create_spell)

    @abstractmethod
    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        pass
    create_artifact = abstractmethod(create_artifact)

    @abstractmethod
    def create_themed_deck(self, size: int) -> Dict:
        pass
    create_themed_deck = abstractmethod(create_themed_deck)

    @abstractmethod
    def get_supported_types(self) -> Dict:
        pass
    get_supported_types = abstractmethod(get_supported_types)
