#!/usr/bin/env python3
"""One-line slogan entry for the make.fun bounty.

Writes the winning slogan (41 characters plus a newline) to
``$MAKEFUN_OUTPUT_DIR/entry.txt``. Standard library only, no I/O
surprises: one deterministic payload, LF endings, UTF-8.
"""

from __future__ import annotations

import os
from pathlib import Path

# The slogan, kept as four short clauses so each beat stays visible
# and no single long literal has to be retyped to change one beat.
_CLAUSES = ("Build it.", "Beat them.", "Bank USDC.", "make.fun.")
_EXPECTED_LEN = 41


def _join_clauses(clauses: tuple[str, ...]) -> str:
    """Join the slogan clauses with single spaces."""
    return " ".join(clauses)


def _check_slogan(line: str) -> str:
    """Guard the exact bytes: length, final stop, brand token, no stray whitespace."""
    if len(line) != _EXPECTED_LEN:
        raise ValueError(f"slogan must be {_EXPECTED_LEN} chars, got {len(line)}")
    if not line.endswith("."):
        raise ValueError("slogan must end with a full stop")
    if "make.fun" not in line:
        raise ValueError("slogan must carry the make.fun brand token")
    if line != line.strip():
        raise ValueError("slogan must not have surrounding whitespace")
    return line


def _output_path() -> Path:
    """Resolve the entry path from the environment, defaulting to cwd."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    folder = Path(base) if base else Path.cwd()
    return folder / "entry.txt"


def _emit(path: Path, payload: str) -> None:
    """Write the payload as exact bytes: slogan + LF, UTF-8, no BOM."""
    blob = (payload + "\n").encode("utf-8")
    if len(blob) != _EXPECTED_LEN + 1:
        raise ValueError(f"entry must be {_EXPECTED_LEN + 1} bytes, got {len(blob)}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(blob)


def main() -> int:
    slogan = _check_slogan(_join_clauses(_CLAUSES))
    _emit(_output_path(), slogan)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
