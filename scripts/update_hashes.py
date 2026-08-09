#!/usr/bin/env python3
"""Regenerate the root per-file SHA-256 ledger."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "SHA256SUMS.txt"


def is_ephemeral(path: Path) -> bool:
    """Return whether *path* is forbidden generated Python cache state."""

    relative = path.relative_to(ROOT)
    return "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


symlinks = [path for path in ROOT.rglob("*") if path.is_symlink()]
if symlinks:
    names = ", ".join(sorted(path.relative_to(ROOT).as_posix() for path in symlinks))
    raise SystemExit(f"refusing to hash symlinks: {names}")

ephemeral = [path for path in ROOT.rglob("*") if path.is_file() and is_ephemeral(path)]
if ephemeral:
    names = ", ".join(sorted(path.relative_to(ROOT).as_posix() for path in ephemeral))
    raise SystemExit(f"refusing to hash generated Python cache files: {names}")

files = []
for path in ROOT.rglob("*"):
    if (
        not path.is_file()
        or ".git" in path.parts
        or path == OUTPUT
    ):
        continue
    files.append(path)

lines = [f"{digest(path)}  {path.relative_to(ROOT).as_posix()}\n" for path in sorted(files)]
OUTPUT.write_text("".join(lines), encoding="utf-8")
print(f"HASHED {len(files)} FILES")
