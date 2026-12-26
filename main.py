#!/usr/bin/env python3
"""One-line ramen recipe entry.

Writes a single sentence (<= 200 characters, per the gate in RULES.txt)
to /output/entry.txt: broth, noodles with timing, tare, toppings, and
one memorable trick, all with concrete numbers a cook can follow.
"""

import os

# The recipe, built from its parts so each required element is explicit:
# broth built by a long rolling boil, a measured shoyu tare plus aroma
# oil, thin noodles with an exact cook time, classic toppings, and the
# trick -- a spoon of back fat torched over the finished bowl so it
# melts into the surface like a second, smoky broth.
BROTH = "Boil 1kg trotters 12h: milky tonkotsu"
TARE = "season 400ml with 30ml shoyu tare, black-garlic oil"
NOODLES = "add 120g thin noodles boiled 90s"
TOPPINGS = "top chashu, 6½-minute egg, scallions"
TRICK = "torch a spoon of back fat over it"

LINE = f"{BROTH}, {TARE}, {NOODLES}, {TOPPINGS}, {TRICK}."


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 200 characters, one line only.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters, gate allows 1-200"
    assert LINE.strip(), "entry must not be only white space"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
