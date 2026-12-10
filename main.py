#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head (Akun 1 / @joyboy1).

Writes one original donut recipe - pandan-coconut yeasted donuts with a
coconut-milk glaze - to /output/entry.txt. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "Pandan-Coconut Yeasted Donuts (makes 12)\n"
    "\n"
    "Dough: 400 g bread flour, 7 g instant yeast, 50 g sugar, 6 g fine salt, "
    "120 ml warm whole milk (40 \u00b0C), 60 ml pandan juice (blend 8 pandan "
    "leaves with 60 ml water, strain), 1 egg, 40 g soft butter.\n"
    "Glaze: 120 g icing sugar, 3 tbsp coconut milk, 1 tsp lime zest. Top "
    "with 40 g toasted coconut flakes.\n"
    "\n"
    "1. Mix flour, yeast, sugar and salt. Add milk, pandan juice and egg; "
    "knead 8 min until smooth. Knead in the butter, 3 min, until shiny and "
    "stretchy.\n"
    "2. Cover and rise 60-75 min until doubled.\n"
    "3. Roll 1.5 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). Rest "
    "30 min until puffy and springy when poked.\n"
    "4. Heat oil to 175 \u00b0C (350 \u00b0F). Fry 3-4 at a time, 60-75 sec per "
    "side, until deep gold. Drain 1 min.\n"
    "5. Whisk the glaze until it ribbons off the spoon. Dip warm donuts, "
    "sprinkle with coconut, and let set 10 min. Eat the same day."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
