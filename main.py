#!/usr/bin/env python3
"""Donut Duel entry v4: emit one complete 1 kg high-protein donut recipe.

Deterministic: the output is a fixed string, so every run produces
byte-identical /output/entry.txt (gate: 1-1000 characters of UTF-8 text).
Re-authored in-window for the 2026-11-30 14:00Z opening.
"""

import os

RECIPE = (
    "GOLDEN 1KG HIGH-PROTEIN DONUTS \u2014 pillowy, crisp, never greasy. Makes 24.\n"
    "DOUGH: high-protein flour 1000g (100%) \u00b7 warm milk 480g (48%) \u00b7 sugar 120g (12%) \u00b7 "
    "butter 100g (10%), softened \u00b7 3 eggs, 150g (15%) \u00b7 instant yeast 14g (1.4%) \u00b7 "
    "salt 18g (1.8%) \u00b7 vanilla 10ml.\n"
    "1. Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead 10 min. "
    "Add butter; knead 8 min until smooth and windowpane-thin.\n"
    "2. Cover; rise 60-90 min at 24-27\u00b0C (75-80\u00b0F) until doubled.\n"
    "3. Roll 1.5cm thick; cut 8cm rings. Proof 30-45 min until puffy. "
    "Poke test: dent springs back slowly.\n"
    "4. Fry in batches at 175-180\u00b0C (350\u00b0F), 60-75 sec per side, golden; drain on a rack.\n"
    "GLAZES: (A) Vanilla: 150g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm. "
    "(B) Chocolate: 150g dark chocolate + 60ml cream, melted; dip, add flaky salt.\n"
    "TIPS: 1) Hold oil at 175-180\u00b0C \u2014 cooler soaks grease, hotter burns outside, raw inside. "
    "2) Never rush proofing: under-proofed = dense. "
    "3) Glaze warm, store airtight, eat today.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(RECIPE)
        os.chmod(path, 0o644)
    except OSError:
        # Local fallback when /output is not writable (never in the sandbox).
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(RECIPE)
        os.chmod(path, 0o644)
    print(f"wrote {path}: {len(RECIPE)} chars, {len(RECIPE.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
