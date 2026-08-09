# Manuscript status

`manuscript.tex` is a core-only source candidate.  It passed a hostile
source-level audit against the canonical certificate, but it has not yet
cleanly compiled or been approved for release.  No `manuscript.pdf` exists and
no visual-preflight claim is made.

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

The PDF workflow and README badge must not be enabled until a final PDF
cleanly rebuilds and passes visual preflight.  The historical census software
mechanism is deliberately described as unknown; the source candidate claims
only the demonstrable error in the published zero cell under the printed
conditions.
