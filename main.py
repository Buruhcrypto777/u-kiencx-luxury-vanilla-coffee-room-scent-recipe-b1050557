#!/usr/bin/env python3
"""
Luxury Vanilla Coffee Room Scent Recipe — entry generator.

Design notes
------------
This program emits one short, self-contained English recipe for a
water-based vanilla-coffee simmer pot (with a cooled reed-jar option).
Every ingredient is an ordinary kitchen item; quantities are given in
millilitres, grams, and spoons so anyone can reproduce the scent
exactly. The method pins down temperature (a gentle 85-90C simmer,
never a boil, which would turn the coffee bitter), timing (20 minutes
to bloom, up to 2 hours on the lowest heat), room use, topping-up,
refresh/storage limits, and safety warnings.

Safety scope: this is a room scent only. It is never meant for skin
application or drinking, it uses no flammable solvent, and the text
warns never to leave a simmering pan unattended and to keep it away
from children and pets.

Output contract
---------------
* Pure Python standard library; no third-party dependencies.
* Writes the entry to ``$OUTPUT_DIR/entry.txt`` when ``OUTPUT_DIR``
  is set, otherwise to ``/output/entry.txt``.
* Creates the output directory if needed.
* Prints the exact entry text to stdout.
* Deterministic: repeated runs produce byte-identical files.
* The entry body is 784 characters (785 with the trailing newline),
  inside the 1-800 character gate.
"""

import os
from pathlib import Path

ENTRY = """Velvet Vanilla-Coffee Simmer Pot
Ingredients: 750 ml water, 2 Tbsp (14 g) coarse dark-roast coffee, 1 tsp vanilla extract, 1 cinnamon stick (3 g), 2 tsp (8 g) brown sugar, 5 g orange peel (no pith), 1/8 tsp salt.
Method: Add all to a pan. Heat to a gentle simmer, 85-90C (185-194F), never boiling (bitter coffee). Simmer uncovered 20 min, stirring at 10 min. Drop to lowest heat to scent a medium room up to 2 hours; add 100 ml hot water if below half.
Aroma: warm vanilla, toasted coffee, then soft cinnamon-orange: rich, smooth, never syrupy.
Refresh: Strain, chill up to 24 h, re-simmer once 30 min, then discard. Or cool, jar it, add 6 bamboo skewers as reeds for 24 h.
Safety: Room scent only; never on skin or to drink. Never leave simmering unattended; keep from children/pets."""


def main() -> None:
    """Write ENTRY (plus one trailing newline) and print it."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY + "\n"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
