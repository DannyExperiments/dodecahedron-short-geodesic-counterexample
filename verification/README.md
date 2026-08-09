# Exact verification

The repository contains exact checks for two distinct finite counterexamples.
The canonical programs certify the headline face word beginning
`1,3,11,...`, with endpoints `0` and `2` and length about `17.512`.  The
independent program certifies a different face path beginning `0,5,6,...`,
with endpoints `0` and `3` and length about `20.587`.  Both are source-type
`A0` short geodesics whose endpoints have graph distance two.  The second is
independent corroboration that the universal conjecture is false; it is not a
relabeling or independent replay of the headline certificate.

## Canonical implementation

- `src/canonical/verify_candidate.py`
- `src/canonical/verify_source_frame.py`
- expected stdout under `logs/canonical_*_expected.txt`
- Python 3.9 or later
- standard library only

## Distinct independent certificate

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
