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
EXPECTED_PDF_SHA256 = (
    "5b1f46eca24f6f3b5a6d8539aa37668dea1fe09a9e7ba12c5d63b6a1fa2f20f6"
)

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
    "audits/public_safe_reports/FRESH_HOSTILE_MATHEMATICAL_AUDIT_2026-08-09.md",
    "audits/public_safe_reports/LITERATURE_PRIORITY_AUDIT_2026-08-09.md",
    "audits/public_safe_reports/PRIORITY_AUDIT_ARCHITECTURE_2026-08-09.md",
    "verification/src/canonical/verify_candidate.py",
    "verification/src/canonical/verify_source_frame.py",
    "verification/src/independent/verify_counterexample.py",
    "formalization/FORMALIZATION_FEASIBILITY.md",
    "paper/manuscript.tex",
    "paper/manuscript.pdf",
    "paper/references.bib",
    "paper/HOSTILE_MANUSCRIPT_AUDIT_PROMPT.md",
    "paper/SOURCE_TO_CANONICAL_COMPARISON.md",
    "paper/BUILD_STATUS.md",
    "paper/PDF_PREFLIGHT.md",
    "formalization/aristotle/GEO-5000007_ARISTOTLE_CORE_REQUEST_PACKET_2026-08-09.zip",
    "release/EVIDENCE_BUNDLE.zip",
    "release/RELEASE_ASSET_SHA256SUMS.txt",
    "release/RELEASE_NOTES_v1.0.0.md",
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
    if "PUBLIC_CANDIDATE_PASS_VISIBILITY_PENDING" not in status:
        raise AssertionError("STATUS.md must retain the reconciled release hold")
    if "No absolute historical-priority or first-discovery claim" not in status:
        raise AssertionError("STATUS.md must retain the priority disclaimer")
    if not (ROOT / "paper/manuscript.pdf").is_file():
        raise AssertionError("exact-source manuscript PDF is required")
    if digest(ROOT / "paper/manuscript.pdf") != EXPECTED_PDF_SHA256:
        raise AssertionError("paper/manuscript.pdf is not the preflighted exact-source artifact")
    build_status = (ROOT / "paper/BUILD_STATUS.md").read_text(encoding="utf-8")
    required_build_markers = [
        "CURRENT_SOURCE_PDF_REBUILD: PASS_PRIVATE_CI",
        "CURRENT_SOURCE_VISUAL_PREFLIGHT: PASS",
        "CURRENT_SOURCE_PDF_PARITY: ESTABLISHED_BY_EXACT_SOURCE_PRIVATE_CI",
        "CURRENT_PDF_STATUS: EXACT_SOURCE_PRIVATE_CI_PASS",
        "CURRENT_PDF_SHA256: 5b1f46eca24f6f3b5a6d8539aa37668dea1fe09a9e7ba12c5d63b6a1fa2f20f6",
        "RELEASE_BADGE_ELIGIBLE: NO",
    ]
    for marker in required_build_markers:
        if marker not in build_status:
            raise AssertionError(f"BUILD_STATUS.md missing current boundary: {marker}")
    preflight = (ROOT / "paper/PDF_PREFLIGHT.md").read_text(encoding="utf-8")
    required_preflight_markers = [
        "CURRENT_SOURCE_PDF_REBUILD: PASS_PRIVATE_CI",
        "CURRENT_SOURCE_VISUAL_PREFLIGHT: PASS",
        "CURRENT_SOURCE_PDF_PARITY: ESTABLISHED_BY_EXACT_SOURCE_PRIVATE_CI",
        "CURRENT_ARTIFACT_VERDICT: PASS_FOR_EXACT_SOURCE_PRIVATE_CI",
        "CURRENT_RELEASE_VERDICT: PUBLIC_CANDIDATE_PASS_VISIBILITY_PENDING",
    ]
    for marker in required_preflight_markers:
        if marker not in preflight:
            raise AssertionError(f"PDF_PREFLIGHT.md missing current boundary: {marker}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "Three independent public-source priority lanes" not in readme:
        raise AssertionError("README.md must record all three independent priority lanes")
    if "apparently new after documented search" not in readme:
        raise AssertionError("README.md must retain the qualified novelty classification")
    if "RELEASE_NOTES_v1.0.0.md" not in readme:
        raise AssertionError("README.md must link the final Version 1.0.0 release notes")

    bibliography = (ROOT / "paper/references.bib").read_text(encoding="utf-8")
    manuscript = (ROOT / "paper/manuscript.tex").read_text(encoding="utf-8")
    if "@article{Fuchs2016" not in bibliography or "10.1007/s40598-016-0040-z" not in bibliography:
        raise AssertionError("references.bib must contain the explicit Fuchs 2016 source")
    if "Fuchs2016" not in manuscript:
        raise AssertionError("manuscript.tex must cite Fuchs 2016 for self-intersections")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        stale_identifier = "2009" + "-" + "34"
        if stale_identifier in path.read_text(encoding="utf-8", errors="strict"):
            raise AssertionError(f"stale Fuchs preprint identifier in {path.relative_to(ROOT)}")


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
