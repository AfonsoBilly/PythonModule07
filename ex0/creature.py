"""Abstract base class shared by every Creature in the DataDeck game."""

from abc import ABC, abstractmethod


class Creature(ABC):
    """A card entity defined by a name and an elemental type."""

    def __init__(self, name: str, type_: str) -> None:
        self.name: str = name
        self.type: str = type_

    @abstractmethod
    def attack(self) -> str:
        """Return a message describing the Creature's attack."""
        ...

    def describe(self) -> str:
        """Return a standard description using name and type."""
        return f"{self.name} is a {self.type} type Creature"
