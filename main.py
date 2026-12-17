#!/usr/bin/env python3
"""
Velvet vanilla-coffee simmer pot: a tiny, fixed-text publisher.

Why I shaped it this way
------------------------
I wanted the fragrance to read like a hotel lobby rather than a
dessert, so the recipe leans on restraint: coarse dark coffee for
toastiness, a single spoon of vanilla for softness, cinnamon and
orange peel for lift, and only a whisper of brown sugar and salt to
round the edges. Water carries everything, which keeps the pan
gentle and avoids any flammable base. Holding the liquid just under
a boil matters most, because rolling heat drags bitterness out of
the grounds and flattens the vanilla.

The wording is deliberately kitchen-practical. Amounts appear both
as spoon measures and grams, the simmer window is named in Celsius
and Fahrenheit, and the refresh path is capped at one chilled
re-use or a day as a reed jar. Those limits are part of the design:
fresh aroma, no stale second-day pot, and clear guardrails that
this belongs in the air of a room, never on skin and never in a cup.

How the script behaves
----------------------
* Standard library only; nothing to install.
* The destination folder comes from ``OUTPUT_DIR`` and falls back
  to ``/output``; the folder is created when missing.
* ``entry.txt`` receives the recipe plus exactly one final newline,
  and the same recipe is echoed to the terminal.
* Before anything is written, the text is sanity-checked for the
  expected length and for its safety line, so an accidental edit
  fails loudly instead of shipping a broken entry.
* No clocks, randomness, or network calls: two runs, same bytes.
"""

import os
from pathlib import Path

ENTRY = """Velvet Vanilla-Coffee Simmer Pot
Ingredients: 750 ml water, 2 Tbsp (14 g) coarse dark-roast coffee, 1 tsp vanilla extract, 1 cinnamon stick (3 g), 2 tsp (8 g) brown sugar, 5 g orange peel (no pith), 1/8 tsp salt.
Method: Add all to a pan. Heat to a gentle simmer, 85-90C (185-194F), never boiling (bitter coffee). Simmer uncovered 20 min, stirring at 10 min. Drop to lowest heat to scent a medium room up to 2 hours; add 100 ml hot water if below half.
Aroma: warm vanilla, toasted coffee, then soft cinnamon-orange: rich, smooth, never syrupy.
Refresh: Strain, chill up to 24 h, re-simmer once 30 min, then discard. Or cool, jar it, add 6 bamboo skewers as reeds for 24 h.
Safety: Room scent only; never on skin or to drink. Never leave simmering unattended; keep from children/pets."""


EXPECTED_LENGTH = 784
REQUIRED_PHRASES = ("85-90C", "Room scent only", "never on skin")


def check_entry(text: str) -> None:
    """Refuse to publish if the fixed recipe has drifted.

    The length gate keeps the entry inside the bounty limit, and
    the phrase checks make sure the temperature guidance and the
    safety warning survive any future tidy-up of the wording.
    """
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry must stay {EXPECTED_LENGTH} characters, "
            f"found {len(text)}"
        )
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    if missing:
        raise ValueError(f"entry is missing required text: {missing!r}")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding whitespace")


def publish(text: str, folder: Path) -> Path:
    """Create ``folder`` if needed and drop ``entry.txt`` inside it."""
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def main() -> None:
    """Validate the recipe, save it, then show it on stdout."""
    check_entry(ENTRY)
    publish(ENTRY, Path(os.environ.get("OUTPUT_DIR", "/output")))
    print(ENTRY)


if __name__ == "__main__":
    main()
