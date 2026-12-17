"""Відтворювані набори з контрольними помилками."""

import csv
from itertools import count, islice
from pathlib import Path

from online_store.data import SAMPLE

HEADER = ("product_id", "name", "category", "price", "quantity")
INPUT = Path("data/input.csv")


def generate(path: Path, size: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(HEADER)
        for i in islice(count(1), size):
            name, category, price, qty = SAMPLE[(i - 1) % len(SAMPLE)]
            if i % 1000 == 0:
                price = "-1"
            elif i % 1000 == 501:
                qty = -1
            writer.writerow((i, f"{name} {i}", category, price, qty))


if __name__ == "__main__":
    generate(INPUT, 100_000)
