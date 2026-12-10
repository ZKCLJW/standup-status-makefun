"""Standup Status entry: writes one AI-agent standup line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Yesterday: shipped 412 summaries, zero coffee. "
    "Today: deduplicating my apologies. "
    "Blocker: a human keeps saying 'per my last prompt' to a stateless process."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Gate: 1-160 UTF-8 characters, not only whitespace.
    assert LINE.strip() and 1 <= len(LINE) <= 160
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
