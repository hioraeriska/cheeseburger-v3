"""One-line cheeseburger recipe entry.

Writes a single recipe line (at most 160 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
Every key ingredient carries an exact gram weight, the griddle temperature
and timing are exact, and the yield closes the line.
"""

import os

RECIPE = (
    "Toast 52g soft bun; sear 45g thin beef 40s/side@190°C, .5g salt, "
    "melt 19g American cheese; 5g ketchup, 2g mustard, 8g pickles, "
    "3g diced onion; wrap 60s. Makes 1"
)


def check_recipe(line: str) -> None:
    # Gate: one line, 1..160 characters, classic components all present.
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    for token in ("bun", "beef", "American cheese", "pickles",
                  "diced onion", "ketchup", "mustard", "190°C"):
        assert token in line, token


def main() -> None:
    check_recipe(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
