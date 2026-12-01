#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - Akun 2 (@wantorieta15).

Writes one plain-text line: a 1-star review of Planet Earth.
Pure stdlib only. No network, no secrets, no dependencies.

The output file holds exactly the review line (119 characters, no
trailing newline), inside the 1-159 character gate in RULES.txt.

Reviser rewrite: the review is assembled from named fragments instead
of one literal constant, and length/sha256 are validated before writing.
"""

import hashlib
import os

# --- review fragments (joined by assemble_review) ---
RATING = "One star."
PRAISE = "Beautiful planet, terrible management:"
COMPLAINT_CLIMATE = "the climate is broken,"
COMPLAINT_RENT = "rent is due every month,"
PUNCHLINE = "and checkout is death."

EXPECTED_LENGTH = 119
EXPECTED_SHA256 = "c8b8db88adddd1184ac4a2a267674cf0b9150c730e545e7ebde1a356b107edfc"


def assemble_review() -> str:
    parts = [RATING, PRAISE, COMPLAINT_CLIMATE, COMPLAINT_RENT, PUNCHLINE]
    return " ".join(parts)


def validate_review(text: str) -> None:
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(f"review length {len(text)} != {EXPECTED_LENGTH}")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"review sha256 mismatch: {digest}")


def resolve_output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(output_dir: str, text: str) -> str:
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    # Direct write (never atomic mkstemp + os.replace: that leaves
    # mode 0600 and the grader cannot read the entry).
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    review = assemble_review()
    validate_review(review)
    write_entry(resolve_output_dir(), review)


if __name__ == "__main__":
    main()
