"""Bubbles That Stay Open — v1: a first generic one-line pancake recipe."""
import os

LINE = "Mix flour, milk and egg into a batter, fry spoonfuls in a hot pan until golden on both sides, and serve warm."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
