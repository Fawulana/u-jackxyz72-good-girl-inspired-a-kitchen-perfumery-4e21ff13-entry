#!/usr/bin/env python3
"""Write one DIY inspired-by perfume recipe (deterministic, offline)."""
import os
from pathlib import Path

RECIPE = """Good Girl Inspired - Kitchen Perfume (30.00 g, ~16% EDP)
Cosmetic-grade, pre-diluted fragrance oils only; obey supplier maximums (IFRA guidance): reduce any excess, top up with alcohol.
Sweet base: almond 0.70 g, tonka bean 0.60 g, vanilla 0.70 g.
Warm middle: coffee 0.60 g, cacao 0.50 g.
Bright floral heart: tuberose 0.90 g, jasmine sambac 0.80 g.
Perfumer's alcohol 25.20 g. Total 30.00 g.
Florals lead, coffee-cacao warms, almond-tonka-vanilla sweetens the base.
1. Gloves on, ventilated, away from flames: weigh base, middle, then heart oils into a clean amber bottle on a tared 0.1 g scale, swirling after each.
2. Add alcohol slowly, cap tightly, shake gently 1 minute.
3. Label name/date. Macerate cool and dark 3-4 weeks: shake gently daily in week 1, then weekly. Rest 48 hours before use.
4. Patch test: one spray on inner elbow, wait 24 hours; do not use if redness, itching or burning. Avoid eyes and broken skin; flammable until dry. External only; keep from children/pets.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
