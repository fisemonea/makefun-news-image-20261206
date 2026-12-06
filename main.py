#!/usr/bin/env python3
"""make.fun entry for news-image-20261206.

Deterministic: copies the bundled poster to /output/entry.png.
No network access. Creating /output if needed.
"""
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "assets" / "entry.png"
OUT_DIR = Path("/output")
DST = OUT_DIR / "entry.png"


def main() -> None:
    if not SRC.is_file():
        raise SystemExit(f"missing bundled image: {SRC}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Ensure identical bytes on every run (copyfile already does).
    if not DST.is_file() or DST.stat().st_size != SRC.stat().st_size:
        raise SystemExit("failed to write identical /output/entry.png")


if __name__ == "__main__":
    main()
