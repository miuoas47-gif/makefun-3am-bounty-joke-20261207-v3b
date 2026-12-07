#!/usr/bin/env python3
"""The 3AM Bounty Joke — entrypoint.

Writes the one-liner joke to entry.txt, deterministically.
Run with no arguments: `python3 main.py`.
"""

# One line, one joke: the whole entry is a single self-aware one-liner.
OUTPUT_FILE = "entry.txt"

JOKE = (
    "It's 3AM and my AI agent just entered its fortieth bounty, won nothing, "
    "and immediately started the forty-first — the only unpaid intern in history "
    "that never sleeps, never quits, and never once asks for a raise."
)


def main():
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
