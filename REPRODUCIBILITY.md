# Reproducibility

The repository contains exact verifiers for two distinct explicit
counterexamples. Neither requires third-party Python packages. The canonical
programs check the headline length-`17.512` witness; the independent program
checks a separate length-`20.587` witness and is not a relabeling of the
headline path.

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

## Distinct independent certificate

Python 3.10 or later:

```bash
python3 verification/src/independent/verify_counterexample.py
```

Compare stdout byte-for-byte with:

```text
verification/logs/independent_expected.txt
```

This file is preserved exactly from an independent construction and uses
`dataclass(slots=True)`, hence the Python 3.10 requirement. Its expected output
records face path `0 -> 5 -> 6 -> ...`, endpoint `3`, graph path `0-19-3`, and
length about `20.5866`; these data deliberately differ from the headline
certificate.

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

The citation-repaired exact manuscript source at commit
`2590ba98890e71ec1067d2a69118b4b5ffd92490` passed pinned private workflow run
`31292333118`. Its exact artifact is `paper/manuscript.pdf`, SHA-256
`5b1f46eca24f6f3b5a6d8539aa37668dea1fe09a9e7ba12c5d63b6a1fa2f20f6`;
it has four A4 pages and passed the text/privacy, metadata, searchability, and
page-by-page visual checks recorded in `paper/PDF_PREFLIGHT.md`. No PDF badge
is authorized until the workflow passes on public `main` and is anonymously
click-tested.
