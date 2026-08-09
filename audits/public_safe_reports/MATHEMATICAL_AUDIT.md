# Independent hostile audit of the core counterexample

Audit date: 2026-08-09
Internet used: no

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

## Independent encoding and replay

The canonical dependency-free verifier replayed unmodified and returned all
exact assertions passed. A second independently written verifier certifies a
different source-type-`A0` distance-two short geodesic: its face path begins
`0 -> 5 -> 6 -> ...`, its endpoints are `0` and `3`, and its length is about
`20.5866`. It is independent corroboration that the universal conjecture is
false, not a relabeling of the headline witness. Its archived source requires
Python 3.10 or later because it uses `dataclass(slots=True)`; the mathematical
audit also replayed it under a syntax-only Python-3.9 compatibility
substitution. The public workflow uses Python 3.11 and executes the archived
source without alteration.

## Scope

No all-length finite-state classification, search completeness theorem,
length bound, or identification between independent labelings is required for
the counterexample. Those claims are excluded from the canonical scope.

This report is one passed audit, not a claim that all release gates are
complete.
