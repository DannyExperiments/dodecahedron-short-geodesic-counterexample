# Independent hostile audit of the core counterexample

Audit date: 2026-08-09
Internet used: no

Witness-equivalence correction: 2026-08-09. The original audit draft
misclassified the independently written verifier as a second witness because
it compared raw circumradius-one coordinates directly with edge-normalized
canonical coordinates. Two exact follow-up adjudications agree that the two
programs encode the same physical witness under relabeling. This correction
changes the evidence classification, not the core counterexample verdict.

## Verdict

```text
CORE_COUNTEREXAMPLE_VERDICT: PASS
SOURCE_CONVENTION_VERIFIED: YES
LITERAL_FACE_PATH_LEGAL: YES
STRICT_OPEN_EDGE_CROSSINGS: YES
NO_INTERMEDIATE_VERTEX: YES
GRAPH_DISTANCE_TWO: YES
SOURCE_TYPE_A0: YES
SELF_INTERSECTION_IS_NOT_A_SOURCE_EXCLUSION: YES
FIRST_INVALID_INFERENCE: NONE
CONFIDENCE: HIGH
```

The audit reconstructed the literal sixteen-face strip independently. It
verified that each consecutive pair shares one physical edge, every unfolded
adjacent pentagon is placed on the opposite side of the shared edge, all
fifteen segment parameters and edge parameters lie strictly in `(0,1)`, and
the crossing parameters occur in the stated order.

Exact collinearity tests over all vertices of all face occurrences found only
the start and terminal vertex occurrences. The endpoints have graph distance
two, witnessed by `0-16-2`, and are not adjacent.

The audit inspected the source convention. Figure 8 fixes the oriented
endpoint rays, the terminal angle uses the reversed terminal tangent, and the
exact developed-frame identity is

```text
-S0 = eta^2*S1.
```

With the strict sector inequalities this gives
`beta-alpha=2*pi/5`, the source predicate for type `A0` on a pentagonal face.

The three transverse face-interior self-intersections are not intermediate
vertex hits and do not violate local geodesicity. The source definition does
not add a simplicity hypothesis.

## Independent same-witness encoding and replay

The canonical dependency-free verifier replayed unmodified and returned all
exact assertions passed. A second independently written verifier uses
`Z[zeta_5]`, different dodecahedron labels, and a circumradius-one pentagon.
The exact vertex relabeling begins `0->0`, `3->2`, and `19->16`; it sends the
independent face path `0 -> 5 -> 6 -> ...` to the full canonical face path,
sends every crossed edge to the canonical crossed-edge list, and sends graph
path `0-19-3` to `0-16-2`.

The independent raw squared displacement is
`118+189*phi=(425+189*sqrt(5))/2`, with raw length about `20.5866`. Its
pentagon side-square is `3-phi`, so its edge-normalized square is exactly
`85+137*phi=(307+137*sqrt(5))/2` and its edge-normalized length is
`17.512014631639`. The program therefore independently implements and replays
the same physical headline witness; it does not supply an additional witness.

Its source requires Python 3.10 or later because it uses
`dataclass(slots=True)`; the mathematical audit also replayed it under a
syntax-only Python-3.9 compatibility substitution. The public workflow uses
Python 3.11 and executes the source without alteration.

## Scope

No all-length finite-state classification, search completeness theorem, or
length bound is required for the counterexample. The cross-encoding
identification is now exact and machine-checked; it is evidence for the same
headline certificate, not a second route to the universal negation. The
stronger claims remain excluded from the canonical scope.

This report is one passed audit, not a claim that all release gates are
complete.
