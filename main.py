#!/usr/bin/env python3
"""Write a Bleu-inspired kitchen perfume recipe to entry.txt."""
import os
from pathlib import Path

ENTRY = """Kitchen Perfume, Bleu-Inspired (50g)
Concentrate 10.0g:
Top 3.0g: lemon 1.8g, grapefruit 0.7g, mint 0.5g.
Heart 2.5g: ginger 1.2g, grapefruit 1.3g.
Base 4.5g: cedarwood 2.0g, sandalwood 1.5g, incense 1.0g.
Plus 40g perfumer's alcohol (95% ethanol). All oils in grams.

1. Weigh base oils into a clean glass jar; add heart, then top. Stir 1 minute.
2. Add alcohol slowly, stir, seal tight.
3. Macerate 14 days in a dark, cool cupboard; shake gently daily.
4. Rest 2 days, filter through a coffee filter into a dark spray bottle. Store cool and dark; use within 6 months.

Patch test first: mix 1 drop perfume with 9 drops carrier oil, dab on inner elbow, wait 24 hours. Skip use if red, itchy, or sore. Keep from eyes and flames.
"""


def main() -> None:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(Path(env_dir) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            return
        except OSError:
            continue
    # Fallback only if the paths above are not writable.
    fallback = Path(__file__).resolve().parent / "entry.txt"
    fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
