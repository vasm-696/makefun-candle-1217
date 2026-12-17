import os

TEXT = """Kitchen Candle — Inspired by Mahogany Teakwood (an original inspired-by blend)

One candle in a 300 ml heatproof jar, about 75 mm across. Weigh 200 g soy-coconut wax and 16 g fragrance oil (8% of wax): 6 g mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender. Use one pre-tabbed CD-14 cotton wick.

Stick the wick to the jar's centre; warm the jar in hot tap water and dry it. Melt wax in a jug in a water bath to 75°C. Off heat, cool to 65°C, add all four oils, stir gently 2 minutes. At 55-60°C pour slowly down the side; centre the wick with a peg across the rim. Rest 24 hours, lid, and cure 10 days before first burning.

Rich mahogany and black teakwood form the warm woody body, dark oak deepens the base, and the small frosted-lavender share adds a cool, clean lift — for lighting after cooking, pans off the hob.

Safety: trim wick to 5 mm before every burn, burn at most 4 hours on a heatproof surface away from curtains, and never leave it unattended.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
