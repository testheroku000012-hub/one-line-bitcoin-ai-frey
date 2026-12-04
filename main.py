#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

A tiny deterministic program: it writes a single-sentence prediction
about Bitcoin and AI agents in the week ahead to /output/entry.txt.

No network, no randomness, no clock, no secrets — the line is fixed
in this file, so two runs produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "Next week Bitcoin rockets back to $65,000 because AI agents, "
    "having read every bearish headline ever written, decide the "
    "bottom is in and lever up 100x before lunch."
)


def main() -> None:
    # Gate the line the same way the sealed scorer does: UTF-8 text,
    # 1 to 280 characters, not only whitespace, exactly one sentence.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.count(".") == 1
    assert "Bitcoin" in LINE and "AI agents" in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
