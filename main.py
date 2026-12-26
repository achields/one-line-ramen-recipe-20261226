#!/usr/bin/env python3
"""Write the one-line ramen recipe to the Make.fun output path.

One sentence, at most 200 characters: broth build, noodle timing,
seasoning, toppings, and the one trick (peanut butter melted into a
miso broth for a silky, tantanmen-like body).
"""

import os
from pathlib import Path

RECIPE = (
    "Simmer 1L chicken stock 15 min with ginger, garlic, 2 tbsp miso, "
    "1 tbsp soy, cook fresh ramen 90 sec in it, top with 6½-min egg, "
    "scallion, corn, chili oil, and melt in 1 tbsp peanut butter for silk."
)
MAX_CHARS = 200


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"

    if "\n" in RECIPE or "\r" in RECIPE:
        raise ValueError("recipe must be a single line")
    if not 1 <= len(RECIPE) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(RECIPE)} characters, limit is {MAX_CHARS}")
    if RECIPE.count(".") != 1 or not RECIPE.endswith("."):
        raise ValueError("recipe must be exactly one sentence")
    # The brief asks for broth, noodles with timing, seasoning, toppings
    # and one memorable trick; refuse to ship a line missing any of them.
    required = ("stock", "ramen 90 sec", "miso", "soy", "egg", "peanut butter")
    missing = [term for term in required if term not in RECIPE]
    if missing:
        raise ValueError(f"recipe is missing required detail: {missing}")

    dest.write_text(RECIPE, encoding="utf-8")

    written = dest.read_text(encoding="utf-8")
    assert written == RECIPE, "output text differs from the recipe"
    print(f"OK entry.txt {len(written)} chars, one line, one sentence")


if __name__ == "__main__":
    main()
