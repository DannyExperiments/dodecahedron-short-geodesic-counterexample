# Release notes for Version 1.0.0

## Headline

An explicit source-type-`A0` short geodesic on the regular dodecahedron joins
vertices at graph distance two, giving a negative answer to Fuchs Conjecture
3.2.

The witness also satisfies every printed condition of the source paper's
reported length-`<120` census.  Its absence from the `A0`/distance-two cell is
therefore a census omission, misclassification, or reporting error; the
historical implementation mechanism is unknown.

## Cross-encoding correction

The canonical verifier and independently written `Z[zeta_5]` verifier encode
the same physical witness under exact relabeling. The latter's value
`20.586607876814725...` is a raw circumradius-one coordinate length; its
pentagon side-square is `3-phi`, and edge normalization gives the canonical
edge-normalized square `85+137*phi=(307+137*sqrt(5))/2` and length
`17.512014631639...`. Version 1.0.0 contains one witness with two exact
encodings, not two witnesses. That relabeling correction itself did not change
the manuscript TeX, PDF, or headline theorem.

## Length-unit repair

An independent gate found that the human-readable proof and manuscript
abstract attached the approximation `17.512...` directly to the squared value
`(307+137*sqrt(5))/2`. The repaired source now states separately

```text
squared edge-unit length = 306.670656458736...,
edge-unit length         = 17.512014631639... .
```

The counterexample and exact formula are unchanged. The unit-corrected source
rebuilt in pinned private-CI run `31297278395`, and the exact returned
four-page PDF passed hash, visual, extracted-text, metadata, and private-text
preflight. The evidence bundle, Aristotle packet, Version 1.0.0 asset ledger,
and root checksum ledger were regenerated afterward.

## Frozen evidence for Version 1.0.0

- manuscript PDF and TeX source;
- exact problem and counterexample proof;
- canonical headline-witness verifier sources and an independently written
  same-witness encoding with exact relabeling and scale normalization;
- public-safe mathematical and literature audits;
- repository and evidence-bundle checksum ledgers; and
- formalization artifacts only to their exact rebuilt scope.

## Scope and status

The three mathematical audit lanes and three priority-search lanes are
complete. The unit-corrected PDF build and visual preflight passed. The result
is described as apparently new after documented search through 2026-08-09, with moderate
confidence; absolute historical priority, human peer review, and formal
verification are not claimed. The public repository and its three authorized
default-branch workflows have passed their gates. The immutable GitHub
Version 1.0.0 release and DOI deposit remain separate post-approval actions.
