"""Abstract factory pattern for creating Creature families."""

from abc import ABC, abstractmethod

from .creature import Creature
from .creatures import Aquabub, Flameling, Pyrodon, Torragon


class CreatureFactory(ABC):
    """Creates the base and evolved Creature of a single family."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Return the base Creature of the family."""
        ...

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Return the evolved Creature of the family."""
        ...


class FlameFactory(CreatureFactory):
    """Factory for the Flame family (Flameling -> Pyrodon)."""

    def create_base(self) -> Creature:
        return Flameling()

    def create_evolved(self) -> Creature:
        return Pyrodon()


class AquaFactory(CreatureFactory):
    """Factory for the Aqua family (Aquabub -> Torragon)."""

    def create_base(self) -> Creature:
        return Aquabub()

    def create_evolved(self) -> Creature:
        return Torragon()
