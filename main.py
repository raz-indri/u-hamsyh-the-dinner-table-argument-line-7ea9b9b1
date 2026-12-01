#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt. Deterministic: no randomness, no network, no input.
"""

LINE = "Pizza is an open-faced sandwich with a marketing department, and cold pizza beats fresh pizza every time."
# One sentence, 16 words, 103 characters: inside the 25-word / 180-char caps.


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
