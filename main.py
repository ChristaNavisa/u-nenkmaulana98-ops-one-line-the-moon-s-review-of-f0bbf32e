#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt.

One fixed line, written fresh for this bounty. No input is read, no
network is used, and the same bytes come out on every run.
"""

import os

LINE = "Four billion years pulling your tides, and the only species that looked back now stares at a screen."

MAX_LEN = 140


def main() -> None:
    if len(LINE) > MAX_LEN or not LINE.strip():
        raise ValueError("entry line must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
