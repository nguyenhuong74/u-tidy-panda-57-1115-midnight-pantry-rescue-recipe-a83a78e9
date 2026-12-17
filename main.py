#!/usr/bin/env python3
"""Write one midnight pantry recipe card to /output/entry.txt."""

import os

CARD = """MIDNIGHT PEANUT-CHILLI NOODLES — serves 1, 10 min
Need: 100g spaghetti or instant noodles; 2 tbsp peanut butter; 1 tbsp soy sauce; 2 tsp rice vinegar or lemon juice; 1 tsp sugar; 1 tsp chilli flakes; 1 garlic clove, grated; 1 egg; 1 tsp oil; 2 spring onions (optional).
1. Boil noodles in salted water till just tender (spaghetti ~9 min, instant ~3). Save 120ml cooking water, then drain.
2. In your bowl, whisk peanut butter, soy, vinegar, sugar, chilli and garlic with 60ml cooking water till glossy, adding more 1 tbsp at a time till it pours like cream.
3. Meanwhile fry egg in oil, medium-high, 2-3 min: white set, edges crisp, yolk still runny.
4. Toss noodles in sauce 30 seconds, loosening with cooking water till every strand shines. Top with egg and spring onions; break yolk over top.
Pro tip: too thick/salty? Add cooking water, never more soy — its starch makes sauce cling, not glue. Too sharp? Pinch more sugar."""


def main() -> None:
    if not 600 <= len(CARD) <= 950:
        raise ValueError(f"card must be 600-950 characters, got {len(CARD)}")
    if CARD.count("\n") < 5:
        raise ValueError("card must span several lines")
    for section in ("Need:", "1.", "Pro tip:"):
        if section not in CARD:
            raise ValueError(f"card is missing its {section!r} section")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
