#!/usr/bin/env python3.13
"""A smart fridge, caught empty-handed at 2 AM, explains itself in one line.

The excuse is fixed, so every run writes identical bytes. The primary
destination is /output/entry.txt; ENTRY_OUTPUT_DIR overrides the directory
(for local testing), and ./output is the fallback when /output cannot be
written. An existing /output directory is never removed, and permission
adjustments are best-effort so a directory owned by someone else cannot
turn a successful write into a failure.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Fourteen words: the fridge pleads helplessness, not innocence -- it was
# only ever a lit box, forced to witness the snack raid it could not stop.
EXCUSE = "At 2 AM I'm just a glowing closet that watched you eat the evidence."


def _best_effort_chmod(target: Path, mode: int) -> None:
    try:
        target.chmod(mode)
    except OSError:
        pass


def _emit(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    _best_effort_chmod(directory, 0o755)
    destination = directory / "entry.txt"
    destination.write_text(EXCUSE + "\n", encoding="utf-8", newline="\n")
    _best_effort_chmod(destination, 0o644)


def _destinations() -> list[Path]:
    override = os.environ.get("ENTRY_OUTPUT_DIR", "").strip()
    if override:
        return [Path(override)]
    return [Path("/output"), Path.cwd() / "output"]


def main() -> int:
    failures: list[str] = []
    for directory in _destinations():
        try:
            _emit(directory)
        except OSError as error:
            failures.append(f"{directory}: {error}")
        else:
            return 0
    print("entry not written (" + "; ".join(failures) + ")", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
