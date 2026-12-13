#!/usr/bin/env python3
"""Write an original Coco Mademoiselle-inspired home perfume recipe.

Built only from the fragrance's public notes; an inspired-by blend with
its own ratios, not the commercial formula, not for sale under that name.
Drop counts keep it beginner-simple; citrus last over doubled musk.
"""
import os
from pathlib import Path

ENTRY = """Citrus Rose Veil: an original home blend inspired by Coco Mademoiselle, not its formula.

Need: 10 ml amber spray bottle, small glass, perfumer's alcohol (95% ethanol), oils below. Count drops with their droppers.

Base first, in the glass: patchouli 4, vetiver 2, vanilla 6, white musk oil 8. Swirl 30 seconds.
Heart: May rose 8, jasmine 6, lychee oil 4. Swirl.
Top last: Sicilian orange 10, bergamot 8. Trick: citrus last, musk doubled, so the sparkle sits on a clean powdery cushion instead of vanishing.

Pour into the bottle, top up with alcohol to 10 ml, shake 20 seconds. Rest dark 7 days, shake daily; right from day 3, rounder by day 7.

Patch-test first; 2 sprays on pulse points, don't rub. Keep from flame, eyes, broken skin, children. Label, date, use within 12 months."""

def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader = Path("/output")
    if grader.is_dir() and os.access(grader, os.W_OK):
        return grader
    return Path(__file__).resolve().parent / "output"

def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    for note in ("orange", "bergamot", "rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "musk"):
        assert note in text.lower(), note
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(dest, 0o755)
    except OSError:
        pass
    target = dest / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text)} chars)")

if __name__ == "__main__":
    main()
