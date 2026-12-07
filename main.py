#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes one line (at most 140 characters) to /output/entry.txt forecasting
how chaotic the 2027 economic crisis will be: a concrete scene, a number,
and a thing a person would say out loud when it happens.
"""

import os

ENTRY = (
    "In 2027 the cashier says 'eggs are $18 — they were $9 last month,' "
    "and the whole line just nods."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
