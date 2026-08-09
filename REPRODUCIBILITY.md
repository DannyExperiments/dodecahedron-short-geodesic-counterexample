# Reproducibility

The repository contains two exact implementations of one explicit
counterexample. Neither requires third-party Python packages. The canonical
programs use edge-normalized coordinates. The independently written program
uses different dodecahedron labels and circumradius-one pentagon coordinates,
then exactly verifies that its face path, crossed edges, and endpoints map to
the canonical headline witness.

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

## Independent encoding of the same certificate

Python 3.10 or later:

```bash
python3 verification/src/independent/verify_counterexample.py
```

Compare stdout byte-for-byte with:

```text
verification/logs/independent_expected.txt
```

This file originated as an independent construction and uses
`dataclass(slots=True)`, hence the Python 3.10 requirement. Its labels differ:
face path `0 -> 5 -> 6 -> ...`, endpoint `3`, and graph path `0-19-3`. The
exact vertex relabeling sends that path to the canonical face path, endpoint
`2`, and graph path `0-16-2`; it also sends every crossed edge to the canonical
crossed-edge list.

The apparent length discrepancy is only coordinate scale. The independent
encoding prints both scales explicitly:

```text
raw squared displacement = 118+189*phi = (425+189*sqrt(5))/2
raw displacement length  = 20.586607876814725...
pentagon side-square      = 3-phi = (5-sqrt(5))/2
edge-normalized square    = 85+137*phi = (307+137*sqrt(5))/2
edge-normalized length    = 17.512014631639...
```

Thus the program is an independent exact encoding and replay of the same
physical witness, not a second counterexample.

## Full local check

```bash
bash scripts/verify.sh
```

On Python 3.9, the full script runs the canonical verifier and reports the
independent encoding as an explicit environment skip. GitHub Actions pins
Python 3.11 and runs both exact implementations of the same witness.

## Repository integrity

```bash
python3 scripts/verify_repository.py
```

This verifies required files, `SHA256SUMS.txt`, the public-safe file policy,
scope exclusions, absence of private paths/internal URLs, and deterministic
evidence-bundle integrity.

The unit-corrected exact manuscript source at commit
`825b394cf0b0d9ad551d9edb1413840081a5af5b` and tree
`7edd8df23e6a90174aa7cc67cb14195d1b089c5d` passed pinned private workflow run
`31297278395`. Its exact artifact is `paper/manuscript.pdf`, SHA-256
`3a5e2f2046ee6b4cab5d9ea74e5f262d703970fe8fc8c9f7d5e0895a2bc3a042`;
it has four A4 pages and passed the text/privacy, metadata, searchability, and
page-by-page visual checks recorded in `paper/PDF_PREFLIGHT.md`. The PDF
workflow subsequently passed on public `main`, and both the badge image and
target were anonymously click-tested before activation.
