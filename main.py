#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - Akun 2 (@wantorieta15).

Writes one plain-text line: a 1-star review of Planet Earth.
Pure stdlib only. No network, no secrets, no dependencies.

The output file holds exactly the review line (119 characters, no
trailing newline), inside the 1-159 character gate in RULES.txt.
"""

import os

ENTRY = "One star. Beautiful planet, terrible management: the climate is broken, rent is due every month, and checkout is death."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Direct write (never atomic mkstemp + os.replace: that leaves
    # mode 0600 and the grader cannot read the entry).
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
