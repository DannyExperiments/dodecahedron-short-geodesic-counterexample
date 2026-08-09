# Manuscript status

`manuscript.tex` is the current core-only manuscript source. It passed a
hostile source-level audit against the canonical certificate; its later source
number and self-intersection citation repairs do not change the mathematics.
`manuscript.pdf` is the exact artifact built from that citation-repaired source
in pinned private CI run `31292333118`. Its four A4 pages passed page-by-page
visual, searchability, metadata, and private-text preflight. Nothing here is
approved for public release.

The final paper must:

- use `amsart`, `a4paper`, and one-inch margins;
- have a brief title and an abstract of at most six sentences;
- state Fuchs Conjecture 3.2 and the negative answer on page one;
- reproduce the full face model, crossing table, exact sign argument,
  no-intermediate-vertex check, graph-distance check, and source-frame proof;
- discuss all three self-intersections explicitly;
- state that the reason the source's reported bounded enumeration missed the
  witness is unknown;
- exclude the unaudited all-length classification;
- include no author entry until human approval; and
- deliver `manuscript.tex`, `manuscript.pdf`, `references.bib`, clean-build
  logs, PDF preflight, and a source-to-canonical comparison.

See [`HOSTILE_MANUSCRIPT_AUDIT_PROMPT.md`](HOSTILE_MANUSCRIPT_AUDIT_PROMPT.md),
[`SOURCE_TO_CANONICAL_COMPARISON.md`](SOURCE_TO_CANONICAL_COMPARISON.md), and
[`BUILD_STATUS.md`](BUILD_STATUS.md).

The PDF badge must not be enabled until the same workflow passes on the public
default branch and its image and target are anonymously click-tested. The historical census software
mechanism is deliberately described as unknown; the source candidate claims
only the demonstrable error in the published zero cell under the printed
conditions.
