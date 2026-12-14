#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Reason Your Cat Judges You" ($2,
https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-reason-your-cat-210fa5a6), by @piratedyan-02.
Gate: 1-200 characters, UTF-8. 130 characters: the cat explains, in its own voice, why it silently judges its owner.
Fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'I judge you because you bought me a $40 bed, then acted surprised when I chose the box it came in — and your warm laptop keyboard.'

def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
