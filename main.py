#!/usr/bin/env python3
"""Entry for the Midnight Pantry Rescue recipe contest (<=1000 chars).

Leftover rice, eggs and frozen peas turned into a crispy one-pan
skillet in twelve minutes, with exact amounts and one pro tip.
"""
import os

ENTRY = """Midnight Pantry Rescue: Crispy Rice & Egg Skillet (serves 1-2, 12 min)

Ingredients: 200 g leftover cooked rice, 2 eggs, 80 g frozen peas or mixed veg, 2 tbsp soy sauce, 1 tsp sesame oil, 1 garlic clove minced, 1 tbsp cooking oil, chili flakes and spring onion if you have them.

Steps:
1. Heat the oil on high; fry the garlic 20 seconds until fragrant.
2. Add the rice in one layer, press flat, and leave 2 minutes until the bottom crisps.
3. Push the rice aside, scramble the eggs in the empty space, then fold everything together.
4. Add peas, soy sauce and sesame oil; toss 1 minute and serve straight from the pan.

Pro tip: day-old dry rice crisps best — if yours is fresh and wet, spread it on a plate for 10 minutes first so it fries instead of steaming."""
LIMIT = 1000  # gate: 1..1000 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
