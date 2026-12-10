#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes the DIY inspired-by recipe to /output/entry.txt.
Deterministic: same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "BR540 at home \u2014 inspired-by EDP, 10 mL at 20%.\n"
    "Buy: saffron absolute, jasmine absolute, amberwood base, "
    "ambergris tincture (or ambrette seed absolute, the legal stand-in), "
    "fir balsam absolute, cedarwood Virginia, ambroxan 10%, "
    "oakmoss absolute, ethyl maltol 10% (for the sugar-cane sweetness), "
    "perfumer's alcohol. Perfumer's Apprentice or Eden Botanicals.\n"
    "Concentrate, 40 drops = 2 mL: saffron 2, jasmine 5, ambergris 4, "
    "amberwood 8, fir balsam 4, cedarwood 5, ambroxan 7, "
    "oakmoss 1 (IFRA-limited), ethyl maltol 4.\n"
    "Mix base first (oakmoss, fir balsam, cedarwood, ambroxan, amberwood), "
    "then heart (ambergris, jasmine), then top (saffron, ethyl maltol). "
    "Swirl, add 8 mL alcohol.\n"
    "Macerate 4 weeks in dark glass, cool and dark, shake weekly. "
    "It smells sharp at first; judge it at week 4, when the saffron "
    "has softened and the amberwood hums.\n"
    "Wear: 1-2 sprays on pulse points, patch-test first. "
    "Store cool, dark, upright; use within 12 months."
)


def main():
    # Gate: the scorer accepts 1 to 1000 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
