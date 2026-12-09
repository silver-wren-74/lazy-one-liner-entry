#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — writes one lazy joke to /output/entry.txt."""
import os

LINE = (
    "Jake set eleven alarms for 6:47 a.m., then texted his boss "
    "'stuck in traffic' from bed — so Mom drove him to work still "
    "in his pajama pants and signed him in herself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
