"""Kitchen Perfumery entry: writes the recipe to /output/entry.txt."""

import os

ENTRY = """Kitchen La Vie: a beginner's inspired-by blend, one 50g bottle.
Weigh these fragrance oils into a clean glass, base first:
praline 1.6g, vanilla 1.8g, tonka bean 0.8g, patchouli 0.6g;
jasmine 1.2g, orange blossom 0.9g, iris 0.7g;
pear 0.8g, blackcurrant 0.6g. Concentrate totals 9.0g.
1. Stir the base oils 30 seconds, stir in the heart, then the top last so the bright pear-blackcurrant opening stays bright.
2. Pour in 41g perfumer's alcohol (50g total, 18% concentrate), cap, and shake 1 minute.
3. Macerate 14 days in a dark cupboard, shaking 10 seconds daily; rest 48 hours, then decant into a spray bottle, leaving any sediment behind.
Patch test first: spray your inner elbow, wait 24 hours, and wear it only if the skin stays calm.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
