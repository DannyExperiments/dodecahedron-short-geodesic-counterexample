# Fresh hostile mathematical audit: GEO-5000007

Audit date: 2026-08-09
Internet used: no
Scope: the literal core counterexample in the current manuscript; the proposed
M10 or all-length classification is expressly excluded.

Witness-equivalence correction: 2026-08-09. The original audit draft compared
the independent verifier's raw circumradius-one length with the canonical
edge-normalized length and therefore mislabeled one physical witness as two.
Two exact follow-up adjudications agree on the relabeling and normalization
below. The core mathematical verdict remains unchanged.

## Primary verdict

```text
CORE_COUNTEREXAMPLE_VERDICT: PASS
SOURCE_FRAME_CONVENTION: PASS
LITERAL_FACE_PATH: PASS
STRICT_OPEN_EDGE_CROSSINGS: PASS
NO_INTERMEDIATE_VERTEX: PASS
GRAPH_DISTANCE_TWO: PASS
SOURCE_TYPE_A0: PASS
EDGE_NORMALIZED_LENGTH_FORMULA: PASS
CROSS_ENCODING_EQUIVALENCE: SAME_PHYSICAL_WITNESS_UNDER_RELABELING
FUCHS_CONJECTURE_3_2_REFUTED: YES
FIRST_INVALID_INFERENCE: NONE
M10_OR_GLOBAL_CLASSIFICATION_IMPORTED: NO
CONFIDENCE: HIGH
```

The current manuscript gives a literal finite counterexample to Fuchs's
Conjecture 3.2.  The counterexample does not depend on a bounded-search
completeness claim, on the unpublished enumeration code, or on any proposed
all-length classification.

## Audited inputs

The exact staged repository tree audited was

```text
6c2063ee7536a9f307a4c623ef2e7d05658de648
```

The decisive input hashes were:

```text
paper/manuscript.tex
0b4201470179c9c4650f4bba01d3632a237fe976a23f85670d400c234dfd09a2

proof/PROBLEM_AND_PROOF.md
6cf86ada5f6f57fb6809f3b991e0a63d436da86e268855a2b1fe1553d9ee7aaf

Fuchs 2021 official PDF
9550009b3a903727a89abba863c520def9bf900b6bec779b63ef6cc82d43f01d

printed-page-502 Figure 8 source image
248756282e6c629dd5a33d44e4c97529c3339edaa2d185c3269bd4205c791a01

printed-page-506 A0 formula source image
b206e8c3c894185c46e8c1531245a0ba8fb9e7dc9f24119e62568d5729b8ff0c
```

## 1. Authoritative source predicate

Printed page 502 of Fuchs's 2021 paper makes Figure 8 part of the definition
of the endpoint angles for an oriented short trajectory in an oriented regular
polygon.  At the terminal endpoint the drawing labels the complementary angle
`pi-beta`; equivalently, `beta` is computed using the selected terminal
forward boundary ray and the reversed terminal tangent.  Printed page 506
then states that type `A0` is always characterized by

```text
beta-alpha = 2*pi/n
```

with no restriction on `alpha`.  A dodecahedral face is a regular pentagon,
so the relevant predicate is `beta-alpha=2*pi/5`.  Printed page 515 states
Conjecture 3.2: a short type-`A0` geodesic beginning at a vertex never ends at
graph distance two.

This audit used that literal Figure-8 convention.  It did not substitute an
unoriented angle or the other incident edge at either endpoint.

## 2. Combinatorial dodecahedron and face word

The twelve supplied oriented face cycles have 20 vertices and 30 edges.
Every edge occurs in exactly two faces, with opposite induced orientations;
every vertex has degree three and belongs to three faces; the complex is
connected and has Euler characteristic `20-30+12=2`.  It is the standard
combinatorial dodecahedral sphere.

The audited face-occurrence word is

```text
1, 3, 11, 8, 6, 5, 1, 3, 11, 10, 8, 6, 4, 5, 2, 1.
```

Its fifteen consecutive common edges are

```text
2-16, 3-13, 7-11, 5-19, 4-14,
0-8, 2-16, 3-13, 7-15, 7-19,
5-19, 5-14, 12-14, 0-12, 0-16.
```

At each step the two shared-edge endpoints coincide in the development, and
the two pentagon centroids lie on opposite sides of the shared edge.  Thus
each transition is the reflected adjacent pentagon, not an unrelated copy on
the same side.

## 3. Legal straight segment and shortness

The endpoint displacement in the exact basis `1, eta`, where
`eta=exp(i*pi/5)`, is

```text
Z = A+B*eta,
A = (31+13*sqrt(5))/2,
B = -17-8*sqrt(5).
```

Solving `tZ=a+s(b-a)` for each displayed crossed edge gives the fifteen exact
rows printed in the manuscript.  Exact sign tests in `Q(sqrt(5))` verify

```text
0 < t_0 < ... < t_14 < 1,
0 < s_j < 1 for every j.
```

The smallest numerical `t`-gap is about `0.0141` and the smallest numerical
edge-boundary margin is about `0.0557`; these decimals are only diagnostics,
while every certification decision was an exact quadratic-field sign test.
A separate five-edge boundary calculation in every face occurrence yields
exactly the intended entry and exit contacts.  Convexity of a regular
pentagon then establishes the literal face itinerary.

Exact determinant tests on all vertices of all sixteen developed face
occurrences find only `(vertex 0,t=0)` and `(vertex 2,t=1)`.  Any surface
vertex hit along this strip would occur as a vertex of the corresponding
developed face, so this excludes every intermediate vertex.  All fifteen
inter-face crossings are in open edge interiors as well.

The three transverse self-intersections occur at regular face-interior
points.  They neither create a vertex hit nor destroy local straightness.
The source conjecture does not impose a simple-image or injectivity condition;
Fuchs explicitly distinguishes non-self-intersecting geodesics elsewhere
when that restriction is intended.

## 4. Endpoint graph distance

In the stated one-skeleton, vertices `0` and `2` are not adjacent.  The face
`F1=[10,8,0,16,2]` contains the two edges `0-16` and `16-2`, so

```text
0-16-2
```

is a two-edge path.  Therefore their graph distance is exactly two.

## 5. Figure-8 endpoint classification

Both endpoint occurrences use the outward-oriented face

```text
F1=[10,8,0,16,2].
```

The source-selected positive boundary rays are consequently

```text
S0: 0->16,
S1: 2->10
```

in the initial and developed terminal occurrences.  Across each face
transition, planar reflection reverses orientation while the outward cycles
of the two adjacent surface faces reverse the common edge.  These two
reversals cancel, so the outward-oriented endpoint frame is transported as a
rotation; no extra terminal edge reversal is permitted.

All four exact sector determinants are strictly positive: `Z` lies strictly
between the two initial corner rays, and `-Z` lies strictly between the two
terminal corner rays.  Hence the endpoint angles are not boundary cases.  The
exact developed-ray identity is

```text
-S0 = eta^2*S1,
```

or equivalently `S1=eta^3*S0`.  Thus the selected terminal boundary ray is
rotated by `3*pi/5` from the selected initial ray.  Since the terminal angle
uses `-Z`, the strict branches give

```text
beta-alpha = pi-3*pi/5 = 2*pi/5.
```

Numerically, only as a check, `alpha` is approximately `5.041282` degrees and
`beta` is approximately `77.041282` degrees.  Their difference is exactly 72
degrees.  The witness is therefore literally source type `A0`.

## 6. Edge-normalized length

In the `A+B*eta` coordinates,

```text
|A+B*eta|^2 = A^2+B^2+phi*A*B,
phi=(1+sqrt(5))/2.
```

For the displayed `Z`, the raw squared displacement is

```text
(425+189*sqrt(5))/2 = 118+189*phi.
```

The canonical circumradius-one pentagon has squared side length

```text
3-phi = (5-sqrt(5))/2.
```

Division therefore gives the edge-normalized formula

```text
(118+189*phi)/(3-phi)
  = 85+137*phi
  = (307+137*sqrt(5))/2.
```

Its square root is approximately `17.512014631639`, exactly as stated in the
repaired manuscript. The squared value itself is approximately
`306.670656458736`; these two quantities must not be conflated.

## 7. Independent encoding and replay

The second verifier uses `Z[zeta_5]` and an independently written
reflection-word implementation. Exact cross-encoding comparison shows that it
certifies the same physical headline witness under relabeling. The vertex map
is

```text
0->0  1->8  2->10  3->2  4->13  5->15  6->6  7->18  8->4  9->14
10->12  11->1  12->9  13->5  14->19  15->7  16->11  17->3  18->17  19->16.
```

Under this map, independent face path `0 -> 5 -> 6 -> ...` becomes the full
canonical face path `1 -> 3 -> 11 -> ...`; every crossed physical edge maps
to the canonical crossed-edge list; endpoints `0,3` become `0,2`; and graph
path `0-19-3` becomes `0-16-2`.

The independent coordinate pentagon has circumradius one. Its raw squared
displacement and raw length are

```text
118+189*phi = (425+189*sqrt(5))/2,
20.586607876814725... .
```

Its side-square is `3-phi=(5-sqrt(5))/2`. Therefore

```text
(118+189*phi)/(3-phi)
  = 85+137*phi
  = (307+137*sqrt(5))/2,
```

with edge-normalized length `17.512014631639...`, exactly the canonical
value. The second program is independent implementation evidence for the
headline witness, not an additional counterexample.

Replay results in the available host environment (Python 3.9.6) were:

```text
canonical verify_candidate.py, unmodified: PASS, stdout byte-matched
canonical verify_source_frame.py, unmodified: PASS, stdout byte-matched
repository scripts/verify.sh: PASS
independent verify_counterexample.py, unmodified: COMPATIBILITY_SKIP
```

The independent script's unmodified local skip is solely because Python 3.9
does not accept `dataclass(slots=True)`; the archived script requires Python
3.10 or later.  An explicitly non-authoritative in-memory compatibility run
removed only the two unsupported `slots=True` decorator keywords.  It passed
all assertions and byte-matched the frozen expected log.  This is consistent
with, but is not represented as, an unmodified replay.  The repository's
Python-3.11 CI is the appropriate route for an unmodified run.

The repaired independent expected log labels the raw-coordinate square and
length separately from the pentagon side-square and edge-normalized exact and
approximate values. It also records the same-witness relabeling verdict and
the exact face-path and crossed-edge matches.

## 8. Conclusion and exact scope

The conjunction of the audited facts is:

1. the segment develops to a legal locally straight dodecahedral geodesic;
2. its only vertex occurrences are its two endpoints;
3. those endpoints have graph distance two; and
4. the source-defined endpoint angles make it type `A0`.

This one witness negates the universal statement in Fuchs's Conjecture 3.2.
The first invalid inference in the current core proof is therefore `NONE`.

The verdict covers only the explicit fifteen-crossing counterexample and its
immediate consequence for the printed bounded-census cell.  It does not
certify an M10 state census, an all-length symbolic classification, a search
completeness theorem, or the historical reason the 2021 computation omitted
the witness.
