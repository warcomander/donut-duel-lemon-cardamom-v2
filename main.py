#!/usr/bin/env python3
"""Lemon-Cardamom Sugar Donuts — writes the recipe to /output/entry.txt.

Donut Duel: Recipes Go Head to Head (make.fun).
Rebuilt from zero after round 1 (rank 1653/2675): every ingredient is now
listed in its own section with an exact amount, sugar and butter splits are
spelled out, and no amount is left for the cook to guess.
No dependencies, no network, no secrets.
"""
import os

RECIPE = """Lemon-Cardamom Sugar Donuts (makes 12)
Dough: 500g bread flour, 180ml whole milk (40C), 7g instant yeast, 60g sugar, 60g unsalted butter (soft), 1 large egg, 8g salt, 1 tsp ground cardamom, zest of 1 lemon.
1. Whisk milk, yeast and 10g of the sugar; rest 10 min until foamy. 2. Mix in flour, the remaining 50g sugar, egg, salt, cardamom and lemon zest; knead 8 min, then knead in the soft butter until smooth, 5 min. 3. Cover; rise 60-90 min at 24-27C until doubled. 4. Roll 1.5cm thick; cut 12 rings (8cm cutter, 3cm hole); rest on a floured tray 30-40 min until puffy. 5. Heat vegetable oil 5cm deep in a deep pot to 175-180C; fry 2-3 at a time, 60-75 sec per side, until deep gold; drain on a rack 2 min.
Coating: 80g caster sugar, 1 tsp ground cardamom, zest of a second lemon, 30g unsalted butter (melted). Mix the sugar, cardamom and lemon zest. Brush warm donuts with the melted butter, toss in the sugar mix until coated. Serve warm."""

assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
assert RECIPE.strip() != "", "recipe must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    # The gate counts characters (1-1000) of the text; the file holds the
    # text plus one trailing newline, so its byte size is len + 1 (ASCII).
    assert os.path.getsize(entry_path) == len(RECIPE.encode("utf-8")) + 1
    print(RECIPE)


if __name__ == "__main__":
    main()
