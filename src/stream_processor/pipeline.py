"""Спільний конвеєр для одного чи кількох CSV."""

from collections.abc import Iterator
from contextlib import closing, contextmanager
from pathlib import Path

from .parsers import Item, Stats, parse, validate
from .readers import clean, read_rows


def records(paths: list[Path], stats: Stats) -> Iterator[Item]:
    for path in paths:
        with closing(read_rows(path)) as rows:
            yield from validate(parse(clean(rows), stats), stats)


@contextmanager
def stream(paths: list[Path], stats: Stats) -> Iterator[Iterator[Item]]:
    with closing(records(paths, stats)) as source:
        yield source
