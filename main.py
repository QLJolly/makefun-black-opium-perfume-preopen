"""Write a beginner inspired-by Black Opium perfume recipe to entry.txt."""

from pathlib import Path

ENTRY = """Inspired-by Black Opium (not affiliated). Notes: top pear, pink pepper; heart black coffee, jasmine, orange blossom; base vanilla, patchouli, cedar.
10.00g batch, 15% concentrate: perfumer's alcohol 8.50g + scent 1.50g: coffee absolute 0.34g, vanilla absolute 0.34g, jasmine absolute 0.18g, orange blossom absolute 0.14g, pear accord 0.14g, pink pepper oil 0.06g, patchouli oil 0.12g, cedarwood oil 0.18g. Grams assume undiluted materials; 10% dilutions need recalculation, not 1:1 swaps.
Weigh (0.01g scale) in glass: base vanilla/patchouli/cedar, heart coffee/jasmine/orange blossom, top pear/pink pepper; add alcohol, cap, shake 1 min. Macerate dark/cool 2-4 weeks, shaking daily week 1, then rest; filter if cloudy, bottle, label/date.
Safety: follow supplier IFRA limits; never wear undiluted concentrate. Patch-test perfume inside elbow 24-48h; stop if red/itchy. Avoid eyes/broken skin. Flammable: keep from flame/heat and children; seek advice if pregnant/sensitive.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
    except OSError:
        target = Path("entry.txt")
    target.write_text(text, encoding="utf-8")
    # Mirror locally so a plain `python3 main.py` run is easy to verify.
    local = Path("entry.txt")
    if local.resolve() != target.resolve():
        local.write_text(text, encoding="utf-8")
    print(f"Wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
