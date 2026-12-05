#!/usr/bin/env python3
"""One-sentence review of a restaurant on the Moon.

Writes exactly one sentence (1-240 characters) to /output/entry.txt.
Deterministic: no randomness, no network, no input files.
"""

import os

SENTENCE = (
    "The Moon's only bistro serves a superb cheese course "
    "in silence under Earthlight, but the dust gets into "
    "everything, the waiter crosses the room at a crawl, and "
    "the $4,000 bill still buys the best view in the solar "
    "system, so book it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
