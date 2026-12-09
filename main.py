"""ETH Tomorrow: Sharpest Price Call.

Writes a single 1-2 sentence ETH call for the next trading day
(10 Dec 2026) to /output/entry.txt.

The call commits to one direction (down), names one specific,
checkable catalyst (spot ETH ETF outflows extending), and gives
one exact invalidation price ($1,467.20, yesterday's high).
"""

import os
import sys

ENTRY = (
    "ETH falls toward $1,381 tomorrow as spot ETH ETF outflows extend, "
    "with the 13% weekly slide failing to spark a bounce. "
    "A trade above $1,467.20 proves this call wrong."
)

# The call must stay unhedged: exactly one direction, one catalyst,
# one exact invalidation price. Reject any hedging word that would
# creep in during an edit.
BANNED_WORDS = ("maybe", "could", "either way", "might", "possibly")


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 240):
        print(f"entry must be 1-240 chars, got {len(text)}", file=sys.stderr)
        sys.exit(1)
    lowered = text.lower()
    for word in BANNED_WORDS:
        if word in lowered:
            print(f"hedging word found in entry: {word}", file=sys.stderr)
            sys.exit(1)
    if "$1,467.20" not in text:
        print("entry is missing its exact invalidation price", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
