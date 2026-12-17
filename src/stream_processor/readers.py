"""Потокове читання CSV та очищення полів."""

import csv
from collections.abc import Iterable, Iterator
from pathlib import Path

from .dataset import HEADER


def read_rows(path: Path) -> Iterator[list[str]]:
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, strict=True)
        if tuple(next(reader, ())) != HEADER:
            raise ValueError("Неправильний заголовок CSV")
        yield from reader


def clean(rows: Iterable[list[str]]) -> Iterator[list[str]]:
    for row in rows:
        yield [field.strip() for field in row]
