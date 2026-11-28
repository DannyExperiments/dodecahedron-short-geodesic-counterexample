#!/usr/bin/env python3
"""Build or check the deterministic sanitized public evidence bundle."""

from __future__ import annotations

import argparse
import hashlib
import io
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "release/EVIDENCE_BUNDLE.zip"
SIDECAR = ROOT / "release/EVIDENCE_BUNDLE.sha256"

ALLOWLIST = [
    "README.md",
    "STATUS.md",
    "ORIGINAL_PROBLEM.md",
    "proof/PROBLEM_AND_PROOF.md",
    "evidence/CENSUS_RECONCILIATION.md",
    "CLAIMS_EVIDENCE_MATRIX.md",
    "CLAIM_SCOPE_AND_LIMITATIONS.md",
    "REPRODUCIBILITY.md",
    "AI_DISCLOSURE.md",
    "PROVENANCE.md",
    "LICENSE_STATUS.md",
    "CITATION.cff",
    "audits/README.md",
    "audits/public_safe_reports/MATHEMATICAL_AUDIT.md",
    "audits/public_safe_reports/FRESH_HOSTILE_MATHEMATICAL_AUDIT_2026-08-09.md",
    "audits/public_safe_reports/LITERATURE_PRIORITY_AUDIT_2026-08-09.md",
    "audits/public_safe_reports/PRIORITY_AUDIT_ARCHITECTURE_2026-08-09.md",
    "verification/README.md",
    "verification/src/canonical/verify_candidate.py",
    "verification/src/canonical/verify_source_frame.py",
    "verification/src/independent/verify_counterexample.py",
    "verification/logs/canonical_candidate_expected.txt",
    "verification/logs/canonical_source_frame_expected.txt",
    "verification/logs/independent_expected.txt",
    "formalization/README.md",
    "formalization/FORMALIZATION_FEASIBILITY.md",
    "paper/manuscript.tex",
    "paper/manuscript.pdf",
    "paper/references.bib",
    "paper/README.md",
    "paper/BUILD.md",
    "paper/BUILD_STATUS.md",
    "paper/PDF_PREFLIGHT.md",
    "paper/SOURCE_TO_CANONICAL_COMPARISON.md",
    "paper/HOSTILE_MANUSCRIPT_AUDIT_PROMPT.md",
    "release/DOI_DEPOSIT.md",
    "release/RELEASE_ASSET_SHA256SUMS.txt",
    "release/RELEASE_NOTES_v1.0.0.md",
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_bytes() -> bytes:
    members = {rel: (ROOT / rel).read_bytes() for rel in ALLOWLIST}
    # Preserve the exact archived README as the public guide evolves.
    members["README.md"] = (ROOT / "release/evidence-inputs/README-v1.txt").read_bytes()
    for archived in ("STATUS.md", "CLAIMS_EVIDENCE_MATRIX.md", "CLAIM_SCOPE_AND_LIMITATIONS.md", "formalization/README.md"):
        filename = archived.replace("/", "-").replace(".md", "-v1.txt")
        members[archived] = (ROOT / "release/evidence-inputs" / filename).read_bytes()
    ledger = "".join(f"{sha(members[rel])}  {rel}\n" for rel in sorted(members))
    members["SHA256SUMS.txt"] = ledger.encode("utf-8")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for rel in sorted(members):
            info = zipfile.ZipInfo(rel, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, members[rel])
    return buffer.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    candidate = build_bytes()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != candidate:
            raise SystemExit("EVIDENCE_BUNDLE_OUT_OF_DATE")
        expected = f"{sha(candidate)}  EVIDENCE_BUNDLE.zip\n"
        if not SIDECAR.is_file() or SIDECAR.read_text(encoding="utf-8") != expected:
            raise SystemExit("EVIDENCE_BUNDLE_SIDECAR_OUT_OF_DATE")
        print("DETERMINISTIC_EVIDENCE_BUNDLE: PASS")
        return
    OUTPUT.write_bytes(candidate)
    SIDECAR.write_text(f"{sha(candidate)}  EVIDENCE_BUNDLE.zip\n", encoding="utf-8")
    print(f"WROTE {OUTPUT}")
    print(f"SHA256 {sha(candidate)}")


if __name__ == "__main__":
    main()
