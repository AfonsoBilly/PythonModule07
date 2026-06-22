"""Test script for the ex1 capabilities package."""

from ex0 import CreatureFactory
from ex1 import (
    HealCapability,
    HealingCreatureFactory,
    TransformCapability,
    TransformCreatureFactory,
)


def test_healing(factory: CreatureFactory) -> None:
    """Describe, attack and heal with the base and evolved Creatures."""
    print("Testing Creature with healing capability")
    creatures = (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    )
    for label, creature in creatures:
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())


def test_transform(factory: CreatureFactory) -> None:
    """Describe, attack, transform, attack again and revert."""
    print("Testing Creature with transform capability")
    creatures = (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    )
    for label, creature in creatures:
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


def main() -> None:
    test_healing(HealingCreatureFactory())
    test_transform(TransformCreatureFactory())


if __name__ == "__main__":
    main()
