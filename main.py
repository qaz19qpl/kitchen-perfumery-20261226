#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Black Opium recipe.

Writes a short DIY perfume recipe to /output/entry.txt.
The recipe is an original homage based on publicly known notes
(black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, cedar); it is not any proprietary formula.
"""

import os
import sys

ENTRY = """Midnight Roast: original homage inspired by Black Opium's public notes, not its proprietary formula. ~30 g eau de parfum, ~18% concentrate.

Grams: black coffee CO2 1.80, vanilla absolute (or vanillin 10% in DPG) 1.35, jasmine sambac 0.60, orange blossom 0.45, pear accord (diluted) 0.30, pink pepper oil 0.18, patchouli oil 0.42, cedarwood 0.30. Concentrate 5.40 g; perfumer's alcohol (190-proof) 24.60 g.

Method: weigh into amber glass, swirl, add alcohol in three pours, stirring between. Cap, shake 30 seconds. Macerate cool/dark 14 days, shaking daily week one; chill 24 hours, filter if hazy, rest 48 hours, bottle. Coffee dark and bitter, vanilla warm beneath: deep gourmand, never cafe syrup. Too sharp, +0.10 g vanilla; flat, +0.05 g pink pepper, rest.

Safety: patch-test inner elbow 24 hours; stop if red/itchy. External only; avoid eyes, broken skin, flame/heat (flammable). Keep from children; avoid in pregnancy. Check IFRA limits.
"""


def main() -> int:
    output_path = "/output/entry.txt"
    parent = os.path.dirname(output_path)
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
