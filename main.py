"""2 A.M. three-ingredient snack: Midnight Carbonara Ramen.

Choice: instant noodles, one egg and one cheese slice are the three things
most likely to actually be in a kitchen at 2 A.M., and together they read
as a named dish rather than a compromise. The method keeps a little noodle
water so the cheese melts into a glossy sauce instead of clumping, and the
egg steams under a lid for exactly a minute so the yolk stays jammy. Every
step has a number, nothing needs chopping, and it eats straight from the
pot, so there is one thing to wash. Revision note: an earlier draft
drained the noodles fully and the cheese clumped; keeping 3 tablespoons
of the starchy water is what makes the sauce glossy instead of stringy.
"""

import os
from pathlib import Path

RECIPE = (
    "Midnight Carbonara Ramen\n"
    "Ingredients: 1 pack instant noodles (with seasoning), 1 egg, "
    "1 slice cheese.\n"
    "Boil the noodles 2 minutes. Drain off all but 3 tablespoons of the "
    "water. Off the heat, stir in the seasoning and tear in the cheese "
    "until it melts into a glossy sauce. Crack the egg on top, put the "
    "lid on for 60 seconds so the white sets and the yolk stays jammy. "
    "Break the yolk, twirl, and eat straight from the pot: salty, rich, "
    "silky, ready in 4 minutes."
)


def main() -> None:
    # Gate: 1-600 characters of UTF-8 text.
    assert 1 <= len(RECIPE) <= 600, f"recipe is {len(RECIPE)} chars, gate is 1-600"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
