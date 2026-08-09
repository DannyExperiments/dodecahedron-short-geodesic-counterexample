# Reproducibility

The repository contains two independent exact verifier implementations.
Neither requires third-party Python packages.

## Canonical verifier

Python 3.9 or later:

```bash
python3 verification/src/canonical/verify_candidate.py
python3 verification/src/canonical/verify_source_frame.py
```

Compare stdout byte-for-byte with:

```text
verification/logs/canonical_candidate_expected.txt
verification/logs/canonical_source_frame_expected.txt
```

The canonical verifier checks:

- the `{5,3}` dodecahedral combinatorial sphere;
- legal reflected placement of all sixteen face occurrences;
- fifteen strictly ordered open-edge crossings;
- exact per-face entry and exit contacts;
- exhaustive no-intermediate-vertex collinearity;
- graph distance two;
- exact endpoint displacement and length;
- the source Figure-8 endpoint-ray identity; and
- strict endpoint angle branches and source type `A0`.

## Independent verifier

Python 3.10 or later:

```bash
python3 verification/src/independent/verify_counterexample.py
```

Compare stdout byte-for-byte with:

```text
verification/logs/independent_expected.txt
```

This file is preserved exactly from an independent encoding and uses
`dataclass(slots=True)`, hence the Python 3.10 requirement.

## Full local check

```bash
bash scripts/verify.sh
```

On Python 3.9, the full script runs the canonical verifier and reports the
independent verifier as an explicit environment skip. GitHub Actions pins
Python 3.11 and runs both exact implementations.

## Repository integrity

```bash
python3 scripts/verify_repository.py
```

This verifies required files, `SHA256SUMS.txt`, the public-safe file policy,
scope exclusions, absence of private paths/internal URLs, and deterministic
evidence-bundle integrity.

A superseded layout-repaired manuscript source passed private workflow run
`31290774033`. Its retained historical PDF is `paper/manuscript.pdf`, SHA-256
`93acb2831ca1f52129a78940d6e67aa1f30d765457bb8680fbc0b97b1c41659d`;
it has three A4 pages and passed the historical text/privacy and visual checks
recorded in `paper/PDF_PREFLIGHT.md`. The current TeX and bibliography contain
a source-number correction and an explicit self-intersection citation, so
source/PDF parity is not established. Exact-source rebuild and page-by-page
visual re-preflight are pending, and no PDF badge is authorized.
