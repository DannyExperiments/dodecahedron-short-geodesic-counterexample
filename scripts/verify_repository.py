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
CURRENT_PDF_SHA256 = (
    "3a5e2f2046ee6b4cab5d9ea74e5f262d703970fe8fc8c9f7d5e0895a2bc3a042"
)
IMMUTABLE_RELEASE_ASSET_LEDGER_SHA256 = (
    "cd6c9a963ee602bb8f4647d772ffcec1b4f6561c0c0c349faf7043bf05799b4d"
)
IMMUTABLE_RELEASE_NOTES_SHA256 = (
    "edd7be749fc7cb1648d08a1909396ae056de6e3c628b741a3651c8be8dbba371"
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
    "release/DOI_DEPOSIT.md",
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
    ".html",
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
        if path.suffix.lower() in forbidden_suffixes and not (
            rel == "visualization/proof.gif"
            and digest(path) == "67ef33702205e435d690bc268a2d2ca430fdb3d5b26c08e5d24ec41a3d4c4516"
        ):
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


def multiply_phi(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    """Multiply a+b*phi pairs using phi^2=phi+1."""

    a, b = x
    c, d = y
    return a * c + b * d, a * d + b * c + b * d


def verify_witness_semantics(files: set[str]) -> None:
    """Prevent a coordinate-scale change from being called a second witness."""

    raw_square = (118, 189)
    side_square = (3, -1)
    edge_normalized_square = (85, 137)
    if multiply_phi(edge_normalized_square, side_square) != raw_square:
        raise AssertionError("raw-to-edge-normalized length identity failed")
    if (
        2 * edge_normalized_square[0] + edge_normalized_square[1],
        edge_normalized_square[1],
    ) != (307, 137):
        raise AssertionError("phi-to-sqrt(5) normalized-length identity failed")

    independent_source = (
        ROOT / "verification/src/independent/verify_counterexample.py"
    ).read_text(encoding="utf-8")
    independent_log = (
        ROOT / "verification/logs/independent_expected.txt"
    ).read_text(encoding="utf-8")
    canonical_log = (
        ROOT / "verification/logs/canonical_candidate_expected.txt"
    ).read_text(encoding="utf-8")

    source_markers = [
        "CANONICAL_VERTEX_RELABELING = (",
        "CANONICAL_FACE_RELABELING = (",
        "CANONICAL_FACE_PATH = (",
        "CANONICAL_CROSSED_EDGES = (",
        "assert edge_normalized_length_sq == Ratio(K(85, 137))",
        "WITNESS_RELATION_TO_CANONICAL: SAME_PHYSICAL_WITNESS_UNDER_RELABELING",
    ]
    for marker in source_markers:
        if marker not in independent_source:
            raise AssertionError(f"independent verifier missing semantic marker: {marker}")

    log_markers = [
        "WITNESS_RELATION_TO_CANONICAL: SAME_PHYSICAL_WITNESS_UNDER_RELABELING",
        "CANONICAL_VERTEX_RELABELING: 0->0 1->8 2->10 3->2",
        "CANONICAL_FACE_PATH_MATCH: PASS",
        "CANONICAL_CROSSED_EDGES_MATCH: PASS",
        "RAW_COORDINATE_LENGTH_SQUARED: 118+189*phi = (425+189*sqrt(5))/2",
        "RAW_COORDINATE_LENGTH_APPROX: 20.586607876814725",
        "PENTAGON_SIDE_SQUARED_IN_RAW_COORDINATES: 3-phi = (5-sqrt(5))/2",
        "EDGE_NORMALIZED_LENGTH_SQUARED: 85+137*phi = (307+137*sqrt(5))/2",
        "EDGE_NORMALIZED_LENGTH_APPROX: 17.512014631639",
    ]
    positions = []
    for marker in log_markers:
        position = independent_log.find(marker)
        if position < 0:
            raise AssertionError(f"independent expected log missing semantic marker: {marker}")
        positions.append(position)
    if positions != sorted(positions):
        raise AssertionError("independent expected log semantic markers are out of order")
    canonical_length_markers = [
        "LENGTH_SQUARED_IN_EDGE_UNITS: 85+137*phi = (307+137*sqrt(5))/2",
        "LENGTH_SQUARED_IN_EDGE_UNITS_APPROX: 306.670656458736",
        "LENGTH_IN_EDGE_UNITS: 17.512014631639",
    ]
    for marker in canonical_length_markers:
        if marker not in canonical_log:
            raise AssertionError(f"canonical expected log lost length marker: {marker}")

    required_public_markers = {
        "README.md": "same physical headline witness under an exact relabeling",
        "REPRODUCIBILITY.md": "same physical witness, not a second counterexample",
        "verification/README.md": "same finite counterexample",
        "CLAIMS_EVIDENCE_MATRIX.md": (
            "same physical headline witness under relabeling"
        ),
        "STATUS.md": "same physical headline witness, not an additional counterexample",
        "PROVENANCE.md": "same physical witness under relabeling",
        "release/RELEASE_NOTES_v1.0.0.md": (
            "same-witness encoding with exact relabeling"
        ),
        "audits/public_safe_reports/MATHEMATICAL_AUDIT.md": (
            "same physical headline witness"
        ),
        "audits/public_safe_reports/FRESH_HOSTILE_MATHEMATICAL_AUDIT_2026-08-09.md": (
            "SAME_PHYSICAL_WITNESS_UNDER_RELABELING"
        ),
        "proof/PROBLEM_AND_PROOF.md": (
            "S = 306.670656458736..., sqrt(S) = 17.512014631639..."
        ),
        "paper/manuscript.tex": (
            "approximately $306.670656458736$; its square root, the edge-unit length, "
            "is approximately $17.512014631639$"
        ),
        "audits/public_safe_reports/PRIORITY_AUDIT_ARCHITECTURE_2026-08-09.md": (
            "Exact squared edge-unit length `(307+137*sqrt(5))/2`"
        ),
        "SECURITY.md": "third-party `xu-cheng/latex-action`, pinned in `pdf.yml`",
    }
    for rel, marker in required_public_markers.items():
        text = (ROOT / rel).read_text(encoding="utf-8")
        if " ".join(marker.split()) not in " ".join(text.split()):
            raise AssertionError(f"{rel} lost the same-witness semantic boundary")

    false_claim_fragments = [
        "two distinct explicit counterexamples",
        "distinct second explicit witness",
        "not a relabeling of the headline witness",
        "certifies a distinct witness rather than a relabeling",
        "different source-type-`a0` distance-two short geodesic",
        "second-counterexample verifier",
        "second exact counterexample verifier",
        "$(307+137\\sqrt5)/2$, approximately $17.512",
        "| exact length `(307+137*sqrt(5))/2`",
        "which is approximately `17.512014631639`",
    ]
    for rel in sorted(files):
        path = ROOT / rel
        if rel == "scripts/verify_repository.py" or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="strict")
        lowered = text.lower()
        for fragment in false_claim_fragments:
            if fragment in lowered:
                raise AssertionError(f"stale distinct-witness claim in {rel}: {fragment!r}")
        if path.suffix.lower() == ".md" and (
            "20.5866" in text or "20.587" in text
        ):
            if not all(marker in lowered for marker in ["raw", "edge-normalized", "17.512"]):
                raise AssertionError(
                    f"raw-coordinate length lacks normalization context in {rel}"
                )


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
    if "Current state: `DOI_DEPOSITED`." not in status:
        raise AssertionError("STATUS.md must record the DOI-deposited state")
    if "No absolute historical-priority or first-discovery claim" not in status:
        raise AssertionError("STATUS.md must retain the priority disclaimer")
    if not (ROOT / "paper/manuscript.pdf").is_file():
        raise AssertionError("exact-source manuscript PDF is required")
    if digest(ROOT / "paper/manuscript.pdf") != CURRENT_PDF_SHA256:
        raise AssertionError("paper/manuscript.pdf is not the recorded exact-source artifact")
    build_status = (ROOT / "paper/BUILD_STATUS.md").read_text(encoding="utf-8")
    required_build_markers = [
        "CURRENT_SOURCE_PDF_REBUILD: PASS_PRIVATE_CI",
        "CURRENT_SOURCE_VISUAL_PREFLIGHT: PASS_ALL_4_PAGES",
        "CURRENT_SOURCE_PDF_PARITY: PASS_EXACT_SOURCE",
        "CURRENT_SOURCE_TREE: 7edd8df23e6a90174aa7cc67cb14195d1b089c5d",
        "CURRENT_SOURCE_COMMIT: 825b394cf0b0d9ad551d9edb1413840081a5af5b",
        "CURRENT_SOURCE_WORKFLOW_RUN: 31297278395",
        "CURRENT_SOURCE_WORKFLOW_JOB: 93204339587",
        "CURRENT_ARTIFACT_ID: 9033381151",
        "CURRENT_ARTIFACT_ZIP_SHA256: d7c53ef2d4ddbea11f6f4b61e7a211454e59a6e094616963bd0412eb08d93c3a",
        "CURRENT_PDF_SHA256: 3a5e2f2046ee6b4cab5d9ea74e5f262d703970fe8fc8c9f7d5e0895a2bc3a042",
        "CURRENT_PDF_STATUS: PASS_EXACT_SOURCE_PRIVATE_CI_ARTIFACT",
        "EVIDENCE_BUNDLE_STATUS: REBUILT_EXACT_SOURCE",
        "PUBLIC_MAIN_COMMIT: ea9c20f27fa2e9fa98d5fb055aa17fe5939b40a7",
        "PUBLIC_MAIN_PDF_WORKFLOW_RUN: 31298395841",
        "RELEASE_BADGE_ELIGIBLE: PASS_PUBLIC_MAIN_ANONYMOUSLY_TESTED",
        "IMMUTABLE_RELEASE_TAG: v1.0.0",
        "IMMUTABLE_RELEASE_COMMIT: 7b403decdc9317f6ba3dc2c4a91243a0bf0c9ff9",
        "IMMUTABLE_RELEASE_PUBLISHED_AT: 2026-08-10T14:34:27Z",
        "VERSION_DOI: 10.5281/zenodo.21875076",
        "DOI_FILE_PARITY: PASS_ALL_6_ASSETS",
    ]
    for marker in required_build_markers:
        if marker not in build_status:
            raise AssertionError(f"BUILD_STATUS.md missing current boundary: {marker}")
    preflight = (ROOT / "paper/PDF_PREFLIGHT.md").read_text(encoding="utf-8")
    required_preflight_markers = [
        "CURRENT_SOURCE_PDF_REBUILD: PASS_PRIVATE_CI",
        "CURRENT_SOURCE_VISUAL_PREFLIGHT: PASS_ALL_4_PAGES",
        "CURRENT_SOURCE_PDF_PARITY: PASS_EXACT_SOURCE",
        "CURRENT_ARTIFACT_VERDICT: PASS_EXACT_SOURCE_PRIVATE_CI",
        "CURRENT_RELEASE_VERDICT: DOI_DEPOSITED",
        "FINAL_EXACT_SOURCE_TREE: 7edd8df23e6a90174aa7cc67cb14195d1b089c5d",
        "FINAL_EXACT_SOURCE_COMMIT: 825b394cf0b0d9ad551d9edb1413840081a5af5b",
        "FINAL_EXACT_WORKFLOW_RUN: 31297278395",
        "FINAL_EXACT_WORKFLOW_JOB: 93204339587",
        "FINAL_ARTIFACT_ID: 9033381151",
        "FINAL_ARTIFACT_ZIP_SHA256: d7c53ef2d4ddbea11f6f4b61e7a211454e59a6e094616963bd0412eb08d93c3a",
        "FINAL_PDF_SHA256: 3a5e2f2046ee6b4cab5d9ea74e5f262d703970fe8fc8c9f7d5e0895a2bc3a042",
        "PUBLIC_MAIN_COMMIT: ea9c20f27fa2e9fa98d5fb055aa17fe5939b40a7",
        "PUBLIC_MAIN_PDF_WORKFLOW_RUN: 31298395841",
        "PUBLIC_DEFAULT_BRANCH_BADGE: ACTIVE_PASSING_ANONYMOUSLY_TESTED",
        "IMMUTABLE_RELEASE_TAG: v1.0.0",
        "IMMUTABLE_RELEASE_COMMIT: 7b403decdc9317f6ba3dc2c4a91243a0bf0c9ff9",
        "VERSION_DOI: 10.5281/zenodo.21875076",
        "DOI_FILE_PARITY: PASS_ALL_6_ASSETS",
    ]
    for marker in required_preflight_markers:
        if marker not in preflight:
            raise AssertionError(f"PDF_PREFLIGHT.md missing current boundary: {marker}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    flat_readme = " ".join(readme.split())
    if "Three independent public-source priority lanes" not in flat_readme:
        raise AssertionError("README.md must record all three independent priority lanes")
    if "apparently new after documented search" not in flat_readme:
        raise AssertionError("README.md must retain the qualified novelty classification")
    if "RELEASE_NOTES_v1.0.0.md" not in readme:
        raise AssertionError("README.md must link the final Version 1.0.0 release notes")
    if "Public evidence status" not in flat_readme or "page-by-page visual preflight" not in flat_readme:
        raise AssertionError("README.md must record public evidence and exact-source PDF status")
    active_badges = [
        "[![Verify public evidence](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/verify.yml/badge.svg?branch=main)]",
        "[![Replay exact certificate](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/replay.yml/badge.svg?branch=main)]",
        "[![PDF build](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/pdf.yml/badge.svg?branch=main)]",
        "[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21875076.svg)](https://doi.org/10.5281/zenodo.21875076)",
    ]
    for badge in active_badges:
        if badge not in readme:
            raise AssertionError(f"README.md missing authorized public-main badge: {badge}")
    if "No Lean badge is shown" not in readme:
        raise AssertionError("README.md must state the no-Lean-badge boundary")
    if re.search(r"\[!\[[^\]]*Lean[^\]]*\]\(", readme, flags=re.IGNORECASE):
        raise AssertionError("README.md must not display a Lean badge")
    doi_readme_markers = [
        "https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/releases/tag/v1.0.0",
        "https://doi.org/10.5281/zenodo.21875076",
        "https://doi.org/10.5281/zenodo.21875075",
        "DOI_DEPOSITED",
        "all six Zenodo files",
    ]
    for marker in doi_readme_markers:
        if marker not in readme:
            raise AssertionError(f"README.md missing release/DOI marker: {marker}")

    current_metadata = [
        ROOT / "README.md",
        ROOT / "STATUS.md",
        ROOT / "MANIFEST.md",
        ROOT / "CLAIMS_EVIDENCE_MATRIX.md",
        ROOT / "CLAIM_SCOPE_AND_LIMITATIONS.md",
        ROOT / "paper/README.md",
        ROOT / "paper/BUILD.md",
        ROOT / "paper/PDF_PREFLIGHT.md",
        ROOT / "release/README.md",
        ROOT / "release/BADGE_ACTIVATION.md",
        ROOT / "release/DOI_DEPOSIT.md",
        ROOT / "release/HUMAN_RELEASE_CHECKLIST.md",
    ]
    for path in current_metadata:
        text = path.read_text(encoding="utf-8")
        if "PUBLIC_MAIN_CI_PASS_RELEASE_PENDING" in text:
            raise AssertionError(f"stale release-pending state in {path.relative_to(ROOT)}")

    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    citation_markers = [
        "date-released: 2026-08-10",
        'doi: "10.5281/zenodo.21875076"',
        'url: "https://doi.org/10.5281/zenodo.21875076"',
        'value: "10.5281/zenodo.21875075"',
        'value: "https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/releases/tag/v1.0.0"',
    ]
    for marker in citation_markers:
        if marker not in citation:
            raise AssertionError(f"CITATION.cff missing release/DOI marker: {marker}")

    doi_record = (ROOT / "release/DOI_DEPOSIT.md").read_text(encoding="utf-8")
    doi_record_markers = [
        "Release ID: `367419756`",
        "Tagged commit: `7b403decdc9317f6ba3dc2c4a91243a0bf0c9ff9`",
        "Tagged tree: `90a30f779b522ec140bb0aff1adc9b9a9550f01c`",
        "Version DOI: <https://doi.org/10.5281/zenodo.21875076>",
        "Concept DOI: <https://doi.org/10.5281/zenodo.21875075>",
        "All six files",
        "No external problem-page notice is asserted",
    ]
    for marker in doi_record_markers:
        if marker not in doi_record:
            raise AssertionError(f"DOI_DEPOSIT.md missing closure marker: {marker}")

    if digest(ROOT / "release/RELEASE_ASSET_SHA256SUMS.txt") != IMMUTABLE_RELEASE_ASSET_LEDGER_SHA256:
        raise AssertionError("immutable Version 1.0.0 asset ledger changed")
    if digest(ROOT / "release/RELEASE_NOTES_v1.0.0.md") != IMMUTABLE_RELEASE_NOTES_SHA256:
        raise AssertionError("immutable Version 1.0.0 release notes changed")

    security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    security_markers = [
        "third-party `xu-cheng/latex-action`",
        "pinned in `pdf.yml`",
        "approved private-CI dependency",
        "No unpinned action, new local binary, or local dependency fetch",
    ]
    flat_security = " ".join(security.split())
    for marker in security_markers:
        if " ".join(marker.split()) not in flat_security:
            raise AssertionError(f"SECURITY.md missing workflow boundary: {marker}")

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
    verify_witness_semantics(files)
    verify_scope()
    verify_archives()
    print(f"PUBLIC_FILES_CHECKED: {len(files)}")
    print("CHECKSUM_LEDGER: PASS")
    print("PRIVACY_AND_REDISTRIBUTION_SCAN: PASS")
    print("WITNESS_SEMANTICS: SAME_PHYSICAL_WITNESS_UNDER_RELABELING PASS")
    print("CANONICAL_SCOPE_SCAN: PASS")
    print("ARCHIVE_INTEGRITY: PASS")
    print("IMMUTABLE_RELEASE_ASSET_LEDGER: PASS_UNCHANGED")
    print("DOI_METADATA_CLOSURE: PASS_DEPOSITED")
    print("PUBLIC_CANDIDATE_VERIFICATION: PASS_DOI_DEPOSITED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
