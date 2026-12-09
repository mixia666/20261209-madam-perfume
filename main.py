"""Madam Moiselle perfume recipe generator.

Writes one short DIY 'inspired by' recipe for Madam Moiselle perfume to
/output/entry.txt, using only the public scent notes. The gate requires
1-280 UTF-8 characters of non-whitespace text.
"""

import os

RECIPE = (
    "Madam Moiselle: 30ml alcohol, top orange 4, mandarin 3, bergamot 3, "
    "orange blossom 2; heart Turkish rose 2, jasmine 2, ylang ylang 1, "
    "mimosa 1; base patchouli, white musk, vanilla, vetiver, tonka, "
    "opoponax 1 each. Macerate 4 wks dark, shake weekly. "
    "Patch-test; never undiluted"
)


NOTES = [
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
]


def main() -> None:
    text = RECIPE.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"recipe is {len(text)} chars, must be 1-280")
    missing = [n for n in NOTES if n.lower() not in text.lower()]
    if missing:
        raise ValueError(f"recipe is missing public notes: {missing}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
