# Manuscript status

`manuscript.tex` is the current core-only manuscript source. It correctly
distinguishes the squared edge-unit value `306.670656458736...` from its square
root, the length `17.512014631639...`. `manuscript.pdf` is the exact returned
artifact from the pinned private-CI build of that source. Its four A4 pages
passed page-by-page visual, searchability, metadata, and private-text
preflight. The paper is public in the repository, but no immutable Version
1.0.0 release or DOI has yet been published.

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
- retain no author entry under the approved repository convention; and
- deliver `manuscript.tex`, `manuscript.pdf`, `references.bib`, clean-build
  logs, PDF preflight, and a source-to-canonical comparison.

See [`HOSTILE_MANUSCRIPT_AUDIT_PROMPT.md`](HOSTILE_MANUSCRIPT_AUDIT_PROMPT.md),
[`SOURCE_TO_CANONICAL_COMPARISON.md`](SOURCE_TO_CANONICAL_COMPARISON.md), and
[`BUILD_STATUS.md`](BUILD_STATUS.md).

The PDF workflow passed on the public default branch, and its image and target
were anonymously click-tested before the badge was enabled. The historical census software
mechanism is deliberately described as unknown; the source candidate claims
only the demonstrable error in the published zero cell under the printed
conditions.
