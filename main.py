"""Bubbles That Stay Open — v2.

v1 was generic with no quantities. v2 adds the flour-to-liquid ratio,
baking powder plus soda against acidic buttermilk, a 10-minute rest,
medium-low heat, the flip cue (bubbles that pop and stay open), and
one sensory landing: crisp edges, soufflé centres.
"""
import os

LINE = "Whisk 250g flour, 2tsp baking powder, 1tsp soda, 300ml buttermilk, egg, 30g butter, just lumpy; rest 10min; medium-low, 80ml ladles, flip when bubbles stay open: crisp edges, soufflé centres."
assert len(LINE) <= 200, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
