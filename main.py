#!/usr/bin/env python3
"""Midnight pantry rescue recipe card (600-950 chars, cap 1000)."""
import os

CARD = """MIDNIGHT MISO-BUTTER NOODLES (1 serving, 12 min)
Fridge empty, cupboard showing off? Rescue:

YOU NEED
90 g spaghetti or instant noodles (skip the sachet)
1 tbsp butter + 1 tsp oil; 1 garlic clove, grated
2 tsp white miso + 1 tsp soy + 1 tsp honey or sugar
1 egg; 80 g frozen peas; 1 tsp lemon juice or vinegar
Chilli flakes and black pepper

METHOD
1. Boil noodles in salted water; peas in last 2 minutes.
   Save 150 ml starchy water, then drain.
2. Melt butter/oil on low; garlic 30 seconds, sweet not brown.
3. Whisk miso, soy, honey, 80 ml hot noodle water: glossy sauce.
4. Off heat, toss noodles/peas through it, loosening with
   splashes of noodle water until strands shine.
5. Push noodles aside, crack in egg, cover 2 min: jammy yolk.
   Finish with lemon, chilli, plenty of pepper.

PRO TIP: miso hates boiling - stir in off the heat; it stays
savoury-sweet, never flat. No miso? Peanut butter + extra soy
does the same rescue, different hero."""

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)
