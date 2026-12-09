#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — Sirius entry.

Writes a single plain-text sentence (max 180 characters) to the output
path given as argv[1] (default /output/entry.txt).

Angle: bloom the seasoning sachet in smoking-hot oil before any water
touches the pan — a tadka-style move that turns flat salty broth into
a glossy, fragrant sauce. One clear upgrade, no extra shopping, vivid
enough to picture (sizzle, gloss, fragrance).
"""

import sys

ENTRY = (
    "Bloom the seasoning sachet in smoking-hot oil for thirty seconds "
    "before the water hits, and flat salty broth turns into a glossy, "
    "fragrant sauce that coats every strand."
)


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    text = ENTRY
    # Self-check against the gate in RULES.txt: UTF-8 text, 1-180 chars.
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1, "entry must be a single sentence"
    # No trailing newline: the gate counts every character in the file.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars ({len(text.encode('utf-8'))} bytes) to {out_path}")


if __name__ == "__main__":
    main(sys.argv)
