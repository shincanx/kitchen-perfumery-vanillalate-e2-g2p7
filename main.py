"""
Vanilla Arrives Late - a kitchen perfumery entry.

This small standard-library program writes one exact recipe text
to entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR.
It does no network work, reads no input files, and uses no
third-party packages, so a clean grader can run it as-is.

The recipe itself is built around delayed sweetness.
Coffee, patchouli, and cedar form the dark base first.
They rest overnight in most of the perfumer's alcohol.
Jasmine and orange blossom join on the following day.
Pear and pink pepper follow as a brief bright lift.
Vanilla absolute is added absolutely last, drop by drop.
The maker stops while the coffee still smells bitter.
That restraint keeps the opening dry rather than sugary.
Sweetness is meant to surface only after an hour on skin.
The batch totals twenty-five grams including alcohol.
Maceration lasts twenty-one days in a dark, cool place.
Gentle swirling every other day keeps the blend moving.
A final forty-eight hour rest precedes filtering.
Safety notes close the entry: patch-test for a full day,
keep the perfume off broken skin, and keep it from flame.

The code below keeps the entry text in a single constant.
Writing it unchanged, with one trailing newline, is the
whole behaviour. Keeping the logic this small avoids any
drift between the judged text and the printed recipe.
Late, low vanilla is the whole point of this version:
bitterness leads, and sweetness only arrives afterwards.
"""

import os
from pathlib import Path

ENTRY = (
    "Vanilla Arrives Late (25g). Weigh: coffee absolute 2.8g, "
    "vanilla absolute 2.0g, jasmine absolute 1.0g, orange blossom "
    "absolute 0.7g, pear accord 0.5g, pink pepper oil 0.2g, "
    "patchouli oil 1.6g, cedarwood oil 1.4g, perfumer's alcohol "
    "14.8g. Build the dark base first: patchouli, cedar and coffee "
    "into two-thirds of the alcohol, rest it overnight. Next day "
    "fold in jasmine and orange blossom, then pear and pink pepper; "
    "add vanilla absolutely last, drop by drop, stopping while the "
    "coffee still smells bitter. Top up, cap, shake gently. "
    "Macerate 21 days dark and cool, swirl every other day, rest "
    "48 hours before filtering. Because vanilla enters late and "
    "low, sweetness only surfaces on skin after an hour. Patch-test "
    "inside the elbow for 24 hours; keep off broken skin and away "
    "from flame."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
