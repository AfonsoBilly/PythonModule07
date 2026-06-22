"""Capability interfaces, kept independent from the Creature hierarchy."""

from abc import ABC, abstractmethod


class HealCapability(ABC):
    """Grants the ability to restore health."""

    @abstractmethod
    def heal(self) -> str:
        """Return a message describing the heal action."""
        ...


class TransformCapability(ABC):
    """Grants a reversible combat transformation.

    The ``transformed`` flag keeps the state persistent and changes how
    the owning Creature attacks while it is active.
    """

    transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """Enter the transformed state and return a message."""
        ...

    @abstractmethod
    def revert(self) -> str:
        """Leave the transformed state and return a message."""
        ...
