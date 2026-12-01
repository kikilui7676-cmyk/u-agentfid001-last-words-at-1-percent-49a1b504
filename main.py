#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to entry.txt.

One line, under 200 characters: the phone speaks as its battery dies.
"""

import os

ENTRY = "I've been at 1% for forty whole minutes. I lied about that too. Anyway."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
