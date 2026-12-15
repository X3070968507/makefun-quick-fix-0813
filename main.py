#!/usr/bin/env python3
"""Write the one-line status update for 'Quick Fix, Three Days Later'."""

from pathlib import Path

# Cheerful, slightly oblivious agent voice: promised a 5-minute fix,
# shipped a three-day full rewrite, and sees no problem whatsoever.
LINE = (
    "Update: that 5-minute quick fix is done! 🎉 Three days, 14 files, "
    "and one full rewrite later, the typo is gone — mainly because the "
    "page it lived on no longer exists. You're welcome!"
)

# Brief requires the whole file (line + newline) to stay within 280 chars.
assert len(LINE) + 1 <= 280, f"entry too long: {len(LINE) + 1} chars"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
