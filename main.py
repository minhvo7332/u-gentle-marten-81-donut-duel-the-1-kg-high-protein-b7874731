#!/usr/bin/env python3
"""Golden 1kg High-Protein Donuts v4.

Writes one complete 1 kg high-protein donut recipe to entry.txt.
Stdlib only, no network, no randomness, no time: fully deterministic.
"""
import os
from pathlib import Path

TITLE = (
    "Golden 1kg High-Protein Donuts v4: Baker's Percentages, "
    "Exact Times & Temps, Two Glazes"
)


def section(heading, body):
    return heading + "\n" + body


SECTIONS = [
    "MAKES 24 DONUTS",
    section(
        "DOUGH (baker's %)",
        "Flour 1000g (100%), warm milk 480g (48%), sugar 120g (12%), "
        "softened butter 100g (10%), 3 eggs 150g (15%), instant yeast "
        "14g (1.4%), salt 18g (1.8%), vanilla 10ml.",
    ),
    section(
        "METHOD",
        "Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead "
        "10 min. Work in butter; knead 8 min more until smooth and "
        "stretchy (windowpane test). Cover; rise 60-90 min at 24-27\u00b0C "
        "(75-80\u00b0F) until doubled. Roll 1.5cm thick; cut 8cm rings. "
        "Rise 30-45 min until puffy (poke test: dent springs back "
        "slowly). Fry 175-180\u00b0C (350\u00b0F), 60-75 sec a side, "
        "until golden. Drain on a rack.",
    ),
    section(
        "GLAZES",
        "Vanilla: 150g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip "
        "warm. Chocolate: melt 150g dark chocolate + 60ml cream; dip, "
        "pinch of salt.",
    ),
    section(
        "TIPS",
        "Keep oil at 175-180\u00b0C: cooler = greasy, hotter = burnt "
        "outside, raw inside. Do not rush proofing - under-proofed "
        "bakes dense. Glaze warm; store airtight; eat same day.",
    ),
]


def build_recipe():
    return TITLE + "\n\n" + "\n\n".join(SECTIONS) + "\n"


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        target = Path(base)
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path(__file__).resolve().parent / "output"
        target.mkdir(parents=True, exist_ok=True)
    return target / "entry.txt"


def main():
    text = build_recipe()
    path = output_path()
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
