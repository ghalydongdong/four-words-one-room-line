#!/usr/bin/env python3
"""Entry for make.fun's "Four Words, One Room: The Line You Said Out Loud".

Writes one line (quoted speech plus one sentence of context) to
/output/entry.txt. Total length is inside the brief's 1-140 character limit.
"""

import os

ENTRY = (
    "The demo had just crashed in front of the whole room. "
    "\"Relax, they already saw the bug — now they only want to see us panic.\""
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
