"""Abstract strategy pattern driving how a Creature acts in battle."""

from abc import ABC, abstractmethod

from ex0 import Creature
from ex1 import HealCapability, TransformCapability


class InvalidStrategyError(Exception):
    """Raised when a strategy is applied to an unsuitable Creature."""


class BattleStrategy(ABC):
    """Defines how a Creature behaves during a tournament fight."""

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Return whether the Creature is suitable for this strategy."""
        ...

    @abstractmethod
    def act(self, creature: Creature) -> None:
        """Run the strategy's actions for the given Creature."""
        ...


class NormalStrategy(BattleStrategy):
    """Suitable for any Creature: it simply attacks."""

    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    """For transforming Creatures: transform, attack, then revert."""

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' "
                f"for this aggressive strategy"
            )
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    """For healing Creatures: attack, then heal."""

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, HealCapability):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' "
                f"for this defensive strategy"
            )
        print(creature.attack())
        print(creature.heal())
