#!/usr/bin/env python3
"""One-Line Office Jokes (entry 1).

Writes a single-line joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Python standard library only; deterministic.
"""

import os

JOKE = (
    "My desk plant died, so HR replaced it with a laminated photo "
    "of a plant and a memo about resilience."
)


def main() -> None:
    line = JOKE.strip()
    # Enforce the bounty gate before writing: 1-199 chars, one line,
    # not only whitespace. Fail loudly rather than submit an invalid entry.
    if not line or len(line) > 199 or "\n" in line:
        raise SystemExit(f"invalid joke line ({len(line)} chars): {line!r}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
