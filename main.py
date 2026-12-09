#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one deadpan commit message to /output/entry.txt.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = "refactor: small cleanup, 214 files, net +1 line, tests pass, nothing to see here, you're welcome"


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
