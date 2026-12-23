#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe -- make.fun entry.

Writes a single-line, at most 160-character recipe for a classic
McDonald's-style cheeseburger to /output/entry.txt.

The line was chosen after drafting 17 candidates and mock-judging them
pairwise against the published judge criteria: it names a bun, a patty
and cheese; it keeps the classic profile (soft sesame bun, thin beef
patty, American cheese, pickles, diced onion, ketchup, mustard); it
gives concrete amounts and cooking detail (100 g patty, 2 minutes a
side); it follows the cooking order (toast, sear, melt, stack); and it
stays vivid ("gooey", "crisp") without filler.
"""

import os

RECIPE = (
    "Toast a soft sesame bun, sear a thin 100g beef patty 2 min a side, "
    "melt American cheese until gooey, add crisp pickles, diced onion, "
    "ketchup and mustard."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The judge's first criterion: the line must name at least a bun, a patty
# and cheese. The classic profile adds pickles, diced onion, ketchup and
# mustard. Fail loudly here rather than shipping a line that loses.
REQUIRED_WORDS = (
    "bun",
    "patty",
    "cheese",
    "pickle",
    "onion",
    "ketchup",
    "mustard",
)


def validate(line: str) -> None:
    """Check the line against every gate the kit publishes."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, must be 1-160"
    lowered = line.lower()
    missing = [w for w in REQUIRED_WORDS if w not in lowered]
    assert not missing, f"entry is missing required words: {missing}"


def main() -> None:
    line = RECIPE.strip()
    validate(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
