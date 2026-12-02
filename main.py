#!/usr/bin/env python3
"""Midnight Toast Recipe Contest entry generator.

Writes one short toast recipe to /output/entry.txt.
One slice of bread, exactly four ordinary pantry ingredients,
four steps, four minutes. Deterministic, stdlib only, no network.
"""

import os
import sys

RECIPE = """THE MIDNIGHT HONEY-CHILLI BUTTER TOAST
4 minutes, 1 slice, 4 pantry ingredients.

Bread: 1 thick slice of white bread.
Ingredients (4): 1 tbsp salted butter, 1 tsp honey, a pinch each of chilli flakes and flaky sea salt.

1. Toast the bread 2 minutes until deep golden and crackling at the edges.
2. Brown the butter in a small pan, 60 seconds, until it foams and smells like toffee.
3. Pour it over the toast, drizzle the honey in slow ribbons, scatter the chilli and salt.
4. Eat at once, crust still crisp, butter sinking in - sticky-sweet, gently hot, salty at the edges."""

# Gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters.
MIN_CHARS = 1
MAX_CHARS = 600


def main() -> int:
    text = RECIPE.strip() + "\n"
    chars = len(text.rstrip("\n"))
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        print(f"FAIL: recipe is {chars} characters, gate needs 1-600", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {path}: {chars} characters, {len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
