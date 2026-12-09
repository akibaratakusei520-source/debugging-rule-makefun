#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule, 200 characters or fewer, that helps
developers and AI coding agents find and fix bugs faster, to
/output/entry.txt.
"""
import os

RULE = (
    "If a bug only happens sometimes, stop reading code and reproduce "
    "it first: shrink the input, freeze the seed and clock, then "
    "bisect \u2014 a bug you can replay on demand is already half fixed."
)

# One sentence, 187 characters: names the real trap (flaky, unreproducible
# state) and hands over a concrete same-day move (shrink, freeze, bisect).
assert len(RULE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
    print(f"Wrote /output/entry.txt ({len(RULE)} chars)")


if __name__ == "__main__":
    main()
