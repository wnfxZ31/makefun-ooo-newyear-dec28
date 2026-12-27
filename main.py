#!/usr/bin/env python3
"""Writes one one-sentence New Year's Day out-of-office reply.

The twist: the auto-reply behaves like a New Year's resolution itself —
prompt and optimistic on day one, quietly abandoned by January 3rd.
Stdlib only.
"""
import os
from pathlib import Path

LINE = (
    "I'm out for New Year's Day, so this auto-reply will do what I do best "
    "in January: respond with optimism, offer no actual help, and quietly "
    "give up by the 3rd."
)
MAX_CHARS = 280


def main() -> None:
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, f"char gate failed: {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    # One sentence: exactly one sentence-ending mark, at the very end.
    assert LINE.endswith("."), "entry must end with a full stop"
    assert sum(LINE.count(mark) for mark in ".!?") == 1, "entry must be one sentence"
    assert "New Year" in LINE, "entry must be for New Year's Day"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    print(f"Wrote {out_path}: {len(LINE)} chars (cap {MAX_CHARS})")
    print(LINE)


if __name__ == "__main__":
    main()
