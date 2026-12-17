"""Ітератор пакетів без втрати останнього неповного пакета."""

from collections.abc import Iterable, Iterator
from itertools import islice
from typing import TypeVar

T = TypeVar("T")


class Batches(Iterator[tuple[T, ...]]):
    def __init__(self, items: Iterable[T], size: int):
        if size <= 0:
            raise ValueError("Розмір пакета має бути додатним")
        self.source = iter(items)
        self.size = size

    def __iter__(self):
        return self

    def __next__(self) -> tuple[T, ...]:
        part = tuple(islice(self.source, self.size))
        if not part:
            raise StopIteration
        return part


def batches(items: Iterable[T], size: int) -> Iterator[tuple[T, ...]]:
    yield from Batches(items, size)
