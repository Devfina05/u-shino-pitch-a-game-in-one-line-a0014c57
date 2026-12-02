"""One-line pitch for make.fun's "Pitch a Game in One Line" bounty.

The program writes a single line (at most 140 characters) to
/output/entry.txt: the pitch for WHISPERLIGHT, a game about the last
lighthouse keeper guiding the dead home, where every ghost ship the
beam saves rewrites one of the keeper's own memories.
"""

import os
import sys

# The pitch: names the game, shows the hook in one concrete moment of
# play (aiming the beam to save a ghost ship), and gives the twist that
# makes a publisher want to play it: the rescued dead rewrite your past.
PITCH = (
    "WHISPERLIGHT: the last lighthouse keeper guides the dead home "
    "\u2014 every ghost ship your beam saves rewrites one of your own "
    "memories."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = PITCH.strip()
    if not text:
        print("pitch is empty", file=sys.stderr)
        return 1
    if text != PITCH.strip() or not text.strip():
        print("pitch must not be only whitespace", file=sys.stderr)
        return 1
    if ":" not in text:
        print("pitch must name the game", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("pitch must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"pitch is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("round-trip check failed", file=sys.stderr)
        return 1
    print(f"wrote {len(text)}-char pitch to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
