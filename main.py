"""Kitchen Candle pivot: a two-pour candle whose scent changes as it burns.

Mechanism: a thin frosted-lavender cap is poured over a deep dark-wood
base, so the cold lavender note leads the first burns and the timber
blend underneath carries the rest of the candle's life.  Wood dominates
the fragrance; lavender is only a trace.
"""

TEXT = """COLD ROOF, DARK TIMBER
A two-pour kitchen candle that changes as it burns: a thin frosted-lavender cap gives a cold first light; beneath it, dark oak, black teakwood and mahogany take over \u2014 winter air over a woodpile.

Fill 200g at 8% fragrance load: soy wax 184g + fragrance 16g. Cotton wick 1.0g, centred.
Bottom layer 160g: wax 147.2g; dark oak 5.0g, black teakwood 4.3g, mahogany 3.5g (fragrance 12.8g).
Top cap 40g: wax 36.8g; frosted lavender 1.5g, mahogany 1.7g (fragrance 3.2g). Lavender is a trace; wood carries it.

Make: melt bottom wax to 85\u00b0C, cool to 75\u00b0C, stir in fragrance for 2 minutes, pour at 65\u00b0C. Set 90 minutes, until firm and matte. Melt top wax to 85\u00b0C, cool to 75\u00b0C, stir in fragrance for 2 minutes, pour at 60\u00b0C slowly over a spoon so the layers stay separate. Cure 7 days.

Burn safely: trim wick to 5mm before each burn, burn max 4 hours at a time on a heatproof surface away from draughts, never leave unattended, and stop with 12mm of wax left."""

# Gram bookkeeping: every layer keeps the same 8% load, and the layers
# sum exactly to the 200g fill.
BOTTOM_WAX = 147.2
BOTTOM_FRAGRANCE = {"dark oak": 5.0, "black teakwood": 4.3, "mahogany": 3.5}
TOP_WAX = 36.8
TOP_FRAGRANCE = {"frosted lavender": 1.5, "mahogany": 1.7}
WICK_G = 1.0
ALLOWED_NOTES = {"mahogany", "black teakwood", "dark oak", "frosted lavender"}


def check_grams() -> None:
    bottom_fragrance = round(sum(BOTTOM_FRAGRANCE.values()), 1)
    top_fragrance = round(sum(TOP_FRAGRANCE.values()), 1)
    wax = round(BOTTOM_WAX + TOP_WAX, 1)
    fragrance = round(bottom_fragrance + top_fragrance, 1)
    assert bottom_fragrance == 12.8, bottom_fragrance
    assert top_fragrance == 3.2, top_fragrance
    assert wax == 184.0, wax
    assert fragrance == 16.0, fragrance
    assert round(wax + fragrance, 1) == 200.0
    assert round(fragrance / (wax + fragrance) * 100, 1) == 8.0
    # Each layer individually holds the 8% load.
    assert round(bottom_fragrance / (BOTTOM_WAX + bottom_fragrance) * 100, 1) == 8.0
    assert round(top_fragrance / (TOP_WAX + top_fragrance) * 100, 1) == 8.0
    # Lavender stays a trace; the wood notes dominate.
    wood = round(fragrance - TOP_FRAGRANCE["frosted lavender"], 1)
    assert wood == 14.5, wood
    # Only the four permitted notes appear, in either layer.
    used = set(BOTTOM_FRAGRANCE) | set(TOP_FRAGRANCE)
    assert used == ALLOWED_NOTES, used
    assert WICK_G == 1.0


def main() -> None:
    check_grams()
    assert len(TEXT) <= 1000, len(TEXT)
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)
    print(f"\n[{len(TEXT)} chars]")


if __name__ == "__main__":
    main()
