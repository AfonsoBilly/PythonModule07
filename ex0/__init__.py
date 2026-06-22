"""ex0 package: exposes Creature factories, never concrete Creatures."""

from .creature import Creature
from .factory import AquaFactory, CreatureFactory, FlameFactory

__all__ = [
    "Creature",
    "CreatureFactory",
    "FlameFactory",
    "AquaFactory",
]
