# Exact verification

Two independent implementations check the same finite counterexample under
different labelings.

## Canonical implementation

- `src/canonical/verify_candidate.py`
- `src/canonical/verify_source_frame.py`
- expected stdout under `logs/canonical_*_expected.txt`
- Python 3.9 or later
- standard library only

## Independent implementation

- `src/independent/verify_counterexample.py`
- expected stdout under `logs/independent_expected.txt`
- Python 3.10 or later (`dataclass(slots=True)`)
- standard library only

The files are preserved exactly from the frozen mathematical candidate input.
The public CI uses Python 3.11 and compares stdout byte-for-byte with the
expected outputs.

The programs make no network requests, install no dependencies, and execute
no external binaries. All certification predicates use exact rational and
quadratic-field arithmetic. Decimal values are printed only after exact
assertions pass.

