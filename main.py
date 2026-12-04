#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one original prediction sentence to /output/entry.txt.
Pure standard library, deterministic output, no network, no randomness,
no time access. The sentence is a fixed string.
"""

import os

SENTENCE = (
    "Next week Bitcoin reclaims $100,000 while an AI agent negotiates its "
    "own salary, buys the dip with the signing bonus, and fires its human "
    "for underperformance."
)


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
