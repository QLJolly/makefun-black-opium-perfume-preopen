"""Write a beginner DIY perfume recipe inspired by publicly known notes."""

import os

ENTRY = """Kitchen Perfumery: Inspired by Black Opium
Not the original formula; only publicly known notes: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.

30.00g batch: 6.00g concentrate (20%) + 24.00g perfumer's alcohol:
Black coffee extract 1.20g
Vanilla absolute 1.20g
Cedarwood (cedar) oil 0.90g
Jasmine absolute 0.60g
Orange blossom absolute 0.60g
Pear fragrance oil 0.60g
Patchouli oil 0.60g
Pink pepper oil 0.30g
Perfumer's alcohol 24.00g
Total 30.00g. Use cosmetic-grade materials and obey supplier IFRA/skin limits; if lower, reduce that item, top up with alcohol.

Method: Weigh oils into clean glass bottle (0.01g scale), add alcohol, cap, shake 1 min. Label date/ingredients. Macerate 14 days cool/dark, shaking daily; rest 2 days, filter if cloudy.

Safety: Patch-test a drop inside elbow, wait 24h; wash off/stop if irritated. Avoid eyes/broken skin; do not ingest. Flammable: keep from heat/flame, children/pets; store capped away from sunlight.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
