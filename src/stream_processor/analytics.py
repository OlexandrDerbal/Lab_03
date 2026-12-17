"""Перетворення та підсумки за один прохід."""

from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from decimal import Decimal

from .batches import batches
from .parsers import Item


@dataclass
class Totals:
    positions: int = 0
    units: int = 0
    value: Decimal = Decimal("0")


@dataclass
class Report:
    groups: dict[str, Totals] = field(default_factory=dict)
    best: Item | None = None
    value: Decimal = Decimal("0")
    positions: int = 0
    parts: int = 0


def transform(items: Iterable[Item]) -> Iterator[tuple[Item, Decimal]]:
    for p in items:
        yield p, p.price * p.quantity


def aggregate(items: Iterable[Item], size: int = 500) -> Report:
    result = Report()
    for part in batches(transform(items), size):
        result.parts += 1
        for p, value in part:
            key = p.category.casefold()
            if key not in result.groups:
                result.groups[key] = Totals()
            group = result.groups[key]
            group.positions += 1
            group.units += p.quantity
            group.value += value
            result.positions += 1
            result.value += value
            if result.best is None or p.price > result.best.price:
                result.best = p
    return result
