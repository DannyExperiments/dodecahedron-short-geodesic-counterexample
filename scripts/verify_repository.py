#!/usr/bin/env python3
"""Verify the sanitized public-candidate surface and its checksum ledger."""

from __future__ import annotations

import hashlib
import re
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "SHA256SUMS.txt"

REQUIRED = {
    "README.md",
    "STATUS.md",
    "ORIGINAL_PROBLEM.md",
    "proof/PROBLEM_AND_PROOF.md",
    "evidence/CENSUS_RECONCILIATION.md",
    "CLAIMS_EVIDENCE_MATRIX.md",
    "CLAIM_SCOPE_AND_LIMITATIONS.md",
    "REPRODUCIBILITY.md",
    "audits/public_safe_reports/MATHEMATICAL_AUDIT.md",
    "verification/src/canonical/verify_candidate.py",
    "verification/src/canonical/verify_source_frame.py",
    "verification/src/independent/verify_counterexample.py",
    "formalization/FORMALIZATION_FEASIBILITY.md",
    "paper/manuscript.tex",
    "paper/references.bib",
    "paper/HOSTILE_MANUSCRIPT_AUDIT_PROMPT.md",
    "paper/SOURCE_TO_CANONICAL_COMPARISON.md",
    "paper/BUILD_STATUS.md",
    "paper/PDF_PREFLIGHT.md",
    "formalization/aristotle/GEO-5000007_ARISTOTLE_CORE_REQUEST_PACKET_2026-08-09.zip",
    "release/EVIDENCE_BUNDLE.zip",
    ".github/workflows/verify.yml",
    ".github/workflows/replay.yml",
    ".github/workflows/pdf.yml",
    ".gitattributes",
    ".gitignore",
    "CITATION.cff",
    "AI_DISCLOSURE.md",
}

TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".py",
    ".sh",
    ".yml",
    ".yaml",
    ".cff",
    ".bib",
    ".json",
    ".toml",
    ".tex",
}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def regular_files() -> set[str]:
    result = set()
    for path in ROOT.rglob("*"):
        if path.is_symlink():
            raise AssertionError(
                f"symlink is forbidden: {path.relative_to(ROOT).as_posix()}"
            )
        if not path.is_file() or ".git" in path.parts:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel == "SHA256SUMS.txt":
            continue
        if "__pycache__" in path.relative_to(ROOT).parts or path.suffix in {".pyc", ".pyo"}:
            raise AssertionError(f"generated Python cache file is forbidden: {rel}")
        result.add(rel)
    return result


def verify_required(files: set[str]) -> None:
    missing = sorted(REQUIRED - files)
    if missing:
        raise AssertionError(f"missing required files: {missing}")


def verify_ledger(files: set[str]) -> None:
    if not LEDGER.is_file():
        raise AssertionError("SHA256SUMS.txt is missing")
    entries: dict[str, str] = {}
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            raise AssertionError(f"malformed checksum line: {line!r}")
        sha, rel = match.groups()
        if rel in entries:
            raise AssertionError(f"duplicate checksum entry: {rel}")
        entries[rel] = sha
    if set(entries) != files:
        missing = sorted(files - set(entries))
        extra = sorted(set(entries) - files)
        raise AssertionError(f"checksum inventory mismatch; missing={missing}, extra={extra}")
    for rel, expected in entries.items():
        actual = digest(ROOT / rel)
        if actual != expected:
            raise AssertionError(f"checksum mismatch: {rel}")


def verify_privacy_and_redistribution(files: set[str]) -> None:
    forbidden_fragments = [
        "/" + "Users" + "/",
        "chatgpt" + ".com/c/",
        "chatgpt" + ".com/s/",
        "sandbox" + ":/",
        "/mnt" + "/data/",
        "codex" + "-remote-attachments",
    ]
    email_pattern = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    forbidden_suffixes = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
    for rel in sorted(files):
        path = ROOT / rel
        if path.suffix.lower() in forbidden_suffixes:
            raise AssertionError(f"image/screenshot excluded from public candidate: {rel}")
        if path.suffix.lower() == ".pdf" and not rel.startswith("paper/"):
            raise AssertionError(f"unexpected PDF outside paper/: {rel}")
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="strict")
        for fragment in forbidden_fragments:
            if fragment in text:
                raise AssertionError(f"private fragment in {rel}: {fragment!r}")
        if email_pattern.search(text):
            raise AssertionError(f"email address found in public candidate: {rel}")


def verify_scope() -> None:
    headline_files = [
        ROOT / "README.md",
        ROOT / "proof/PROBLEM_AND_PROOF.md",
        ROOT / "ORIGINAL_PROBLEM.md",
        ROOT / "paper/MANUSCRIPT_PRODUCTION_PROMPT.md",
        ROOT / "paper/manuscript.tex",
    ]
    prohibited = [
        "2,274,480",
        "2274480",
        "B4 -> B2",
        "A0 -> A3",
        "complete all-length classification",
    ]
    for path in headline_files:
        text = path.read_text(encoding="utf-8")
        for phrase in prohibited:
            if phrase in text:
                raise AssertionError(f"quarantined extension imported into {path.name}: {phrase}")
    status = (ROOT / "STATUS.md").read_text(encoding="utf-8")
    if "CORE_PASS_CENSUS_RECONCILED_RELEASE_HOLD" not in status:
        raise AssertionError("STATUS.md must retain the reconciled release hold")
    if "No absolute historical-priority or first-discovery claim" not in status:
        raise AssertionError("STATUS.md must retain the priority disclaimer")
    if (ROOT / "paper/manuscript.pdf").exists():
        raise AssertionError("source-only preparation must not contain a manuscript PDF")
    build_status = (ROOT / "paper/BUILD_STATUS.md").read_text(encoding="utf-8")
    if "COMPILE_ATTEMPTED_IN_THIS_PREPARATION_PASS: YES" not in build_status:
        raise AssertionError("BUILD_STATUS.md must record the private CI compile attempt")
    if "LAST_COMPILE_RESULT: FAILED_NONMATHEMATICAL_TEX_DECLARATION_REPAIRED_RERUN_PENDING" not in build_status:
        raise AssertionError("BUILD_STATUS.md must retain the exact pending rerun state")


def verify_archives() -> None:
    for rel in [
        "release/EVIDENCE_BUNDLE.zip",
        "formalization/aristotle/GEO-5000007_ARISTOTLE_CORE_REQUEST_PACKET_2026-08-09.zip",
    ]:
        with zipfile.ZipFile(ROOT / rel) as archive:
            bad = archive.testzip()
            if bad is not None:
                raise AssertionError(f"corrupt archive member in {rel}: {bad}")
            names = archive.namelist()
            if len(names) != len(set(names)):
                raise AssertionError(f"duplicate archive member in {rel}")
            if any(name.startswith("/") or ".." in Path(name).parts for name in names):
                raise AssertionError(f"unsafe archive path in {rel}")


def main() -> int:
    files = regular_files()
    verify_required(files)
    verify_ledger(files)
    verify_privacy_and_redistribution(files)
    verify_scope()
    verify_archives()
    print(f"PUBLIC_FILES_CHECKED: {len(files)}")
    print("CHECKSUM_LEDGER: PASS")
    print("PRIVACY_AND_REDISTRIBUTION_SCAN: PASS")
    print("CANONICAL_SCOPE_SCAN: PASS")
    print("ARCHIVE_INTEGRITY: PASS")
    print("PUBLIC_CANDIDATE_VERIFICATION: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
