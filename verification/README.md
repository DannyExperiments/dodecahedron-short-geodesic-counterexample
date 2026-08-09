# Exact verification

The repository contains two exact implementations of the same finite
counterexample. The canonical programs certify the headline face word
beginning `1,3,11,...`, with endpoints `0` and `2` and edge-normalized length
about `17.512`. The independently written program uses a face path beginning
`0,5,6,...` and endpoints `0` and `3`, then proves an exact vertex/face
relabeling to the canonical path and endpoints. Its raw coordinate length
about `20.5866` divides by the circumradius-one pentagon side length to give
the same edge-normalized length `17.512014631639`.

## Canonical implementation

- `src/canonical/verify_candidate.py`
- `src/canonical/verify_source_frame.py`
- expected stdout under `logs/canonical_*_expected.txt`
- Python 3.9 or later
- standard library only

## Independent same-witness encoding

- `src/independent/verify_counterexample.py`
- expected stdout under `logs/independent_expected.txt`
- Python 3.10 or later (`dataclass(slots=True)`)
- standard library only

The public CI uses Python 3.11 and compares stdout byte-for-byte with the
expected outputs. The independent output explicitly records the relabeling,
raw-coordinate square and length, pentagon side-square, and exact and
approximate edge-normalized values.

The programs make no network requests, install no dependencies, and execute
no external binaries. All certification predicates use exact rational and
quadratic-field arithmetic. Decimal values are printed only after exact
assertions pass.
