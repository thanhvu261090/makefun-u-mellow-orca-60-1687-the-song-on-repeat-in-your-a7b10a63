#!/usr/bin/env python3
"""The Song on Repeat in Your Headphones the Longest.

Deterministic, stdlib only. Writes entry.txt to MAKEFUN_OUTPUT_DIR
(default /output, created if needed) and prints the same line.
"""
import os

# Polish: title plus the exact replay moment — beat switch, fogged window,
# one earbud out for the driver's radio — no explanation, just the scene.
# Finisher polish: the thumb hits replay before the lights pass, so the
# song never really ends — that loop is the whole entry.
ENTRY = (
    "\"Nights\" by Frank Ocean — the 3:30 beat switch, fogged night-bus "
    "window, one earbud out, my thumb on replay before the lights passed."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
