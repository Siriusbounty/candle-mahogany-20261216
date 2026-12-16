#!/usr/bin/env python3
"""Frosted Lavender over Dark Wood - original inspired-by kitchen candle recipe.

Deterministic: writes the same entry.txt on every run.
Amounts check: wax 147 + 37 = 184 g; fragrance 6 + 4 + 3.5 + 2.5 = 16 g
(8% of the 200 g pour); total pour 184 + 16 = 200 g.
"""
import os

ENTRY = """Frosted Lavender over Dark Wood (original inspired-by recipe, not a branded formula)

Makes one 200 g candle in a 240 ml heatproof jar. Weigh everything first on a kitchen scale.
Wax 184 g: soy 147 g + coconut 37 g.
Fragrance 16 g (8% load): frosted lavender 6 g, rich mahogany 4 g, black teakwood 3.5 g, dark oak 2.5 g.
Pour total: 184 + 16 = 200 g.
Wick: one cotton wick, about 2 g, for a 70-75 mm jar; fix centred before pouring.

1. Melt wax in a bain-marie to 75\u00b0C, stirring gently; no direct flame.
2. Off heat at 65\u00b0C, add fragrance and stir slowly for 2 minutes.
3. Pour into a warmed jar at 55-60\u00b0C in a thin stream; tap sides to release bubbles and keep wick centred.
4. Cool undisturbed 24 hours, lid, cure 7-14 days in the dark. Cold lavender opens first; dark woods warm underneath.

Safety: trim wick to 5 mm before each burn; burn at most 4 hours; never leave unattended; keep away from children, pets and drafts; stop with 10 mm wax left.
"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
