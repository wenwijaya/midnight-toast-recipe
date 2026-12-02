"""Midnight Toast Recipe — make.fun program/v1 entry.

Writes one short toast recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): a single slice of bread, at most four
ordinary pantry ingredients, steps a first-time cook can follow in
three minutes. Deterministic, no network, no input files.
"""

import os
import sys

RECIPE = """Midnight Honey-Chilli Peanut Toast

Toast one thick slice of white bread until golden at the edges and soft in the middle. While it is still hot, butter it with 1 tablespoon of salted butter so it melts right in. Spread 2 tablespoons of crunchy peanut butter edge to edge. Drizzle 1 teaspoon of honey in slow ribbons, then scatter a pinch of chilli flakes on top. Salty, sweet and warm, with a gentle heat that wakes the honey up — crisp, creamy, ready in three minutes, no pan, no mess, just the midnight snack you dream about."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # The sealed gate only accepts 1-600 characters: refuse to write an
    # entry that cannot pass it, and say so plainly.
    if not 1 <= len(RECIPE) <= 600:
        print(f"recipe is {len(RECIPE)} characters, outside the 1-600 gate",
              file=sys.stderr)
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE + "\n")
    except Exception as exc:  # keep exit 0; still report the failure
        print(f"failed to write entry.txt: {exc}", file=sys.stderr)
        return 0
    print(f"wrote {path} ({len(RECIPE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
