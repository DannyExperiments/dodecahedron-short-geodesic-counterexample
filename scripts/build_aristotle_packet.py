#!/usr/bin/env python3
"""Build a deterministic, private-submission-safe Aristotle request packet."""

from __future__ import annotations

import hashlib
import io
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "formalization/aristotle/GEO-5000007_ARISTOTLE_CORE_REQUEST_PACKET_2026-08-09.zip"
SIDECAR = OUTPUT.with_suffix(".sha256")

ALLOWLIST = [
    "ORIGINAL_PROBLEM.md",
    "proof/PROBLEM_AND_PROOF.md",
    "CLAIMS_EVIDENCE_MATRIX.md",
    "CLAIM_SCOPE_AND_LIMITATIONS.md",
    "formalization/FORMALIZATION_FEASIBILITY.md",
    "formalization/aristotle/PROMPT.md",
    "formalization/aristotle/FORMALIZATION_TARGET.md",
    "verification/src/canonical/verify_candidate.py",
    "verification/src/canonical/verify_source_frame.py",
    "verification/logs/canonical_candidate_expected.txt",
    "verification/logs/canonical_source_frame_expected.txt",
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    members = {rel: (ROOT / rel).read_bytes() for rel in ALLOWLIST}
    read_first = b"""# Read first\n\nFormalize only the exact core counterexample. Read PROMPT.md and FORMALIZATION_TARGET.md, then the original problem, proof, evidence matrix, feasibility report, and exact verifier sources. The separate all-length classification is not in scope.\n"""
    members["READ_FIRST.md"] = read_first
    ledger = "".join(f"{sha(members[rel])}  {rel}\n" for rel in sorted(members))
    members["SHA256SUMS.txt"] = ledger.encode("utf-8")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for rel in sorted(members):
            info = zipfile.ZipInfo(rel, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, members[rel])
    data = buffer.getvalue()
    OUTPUT.write_bytes(data)
    SIDECAR.write_text(f"{sha(data)}  {OUTPUT.name}\n", encoding="utf-8")
    print(f"WROTE {OUTPUT}")
    print(f"SHA256 {sha(data)}")


if __name__ == "__main__":
    main()

