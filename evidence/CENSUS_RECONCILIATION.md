# Source-census reconciliation

## Verdict

The explicit witness satisfies every condition printed for the bounded census
reported on page 515 of Fuchs's 2021 paper:

- it begins at the fixed initial vertex and its first segment lies in the
  fixed initial face;
- its exact initial angle satisfies `0<alpha<pi/5<3*pi/10`;
- its edge-normalized length is approximately `17.512`, hence below 120;
- it has no intermediate vertex hit;
- the Figure-8 source frame gives exactly `beta-alpha=2*pi/5`, so its type is
  `A0`; and
- its endpoint has graph distance exactly two from its start.

The paper reports an exhaustive list of 3,750 qualifying geodesics and a zero
in the `A0`/distance-two cell.  That published zero is therefore an omission,
misclassification, or reporting error under the printed conditions.

## Tested convention hypotheses

The exact source-frame replay rejects an adjacent-terminal-ray convention,
wrong terminal-tangent orientation, angular-sector exclusion, length-unit
mismatch, graph-distance mismatch, intermediate-vertex hit, and boundary
degeneracy.

The path is self-intersecting and repeats faces.  This does not supply a
published exclusion: the 2021 census and Conjecture 3.2 state no simplicity or
no-repeated-face condition.  Fuchs's 2009 MPIM preprint expressly uses the
qualifier *non-self-intersecting* when that restriction is intended and treats
self-intersecting geodesics as geodesics.

## Remaining historical uncertainty

The original enumeration code and raw 3,750-entry list were not located.
Consequently, the evidence cannot determine whether the program silently
filtered repeated-face paths, generated an incomplete word family, used an
incorrect endpoint-ray classifier, or lost the entry during tabulation.
That implementation-history question is independent of the exact
counterexample.

## Scope boundary

This reconciliation supports only the literal core counterexample and the
correction of the published census cell.  It does not establish any all-length
classification.  The separate all-length route remains a future research
direction with status `NOT_PROVED` and is excluded from this repository's
theorem.

## Sources and exact evidence

- Dmitry Fuchs, *Billiard Trajectories in Regular Polygons and Geodesics on
  Regular Polyhedra*, Arnold Mathematical Journal 7 (2021), 493--517,
  DOI `10.1007/s40598-020-00170-8`, especially printed pages 502, 506, and
  515.
- Dmitry Fuchs, *Geodesics on a regular dodecahedron*, MPIM Preprint Series
  2009 (91).
- [`../proof/PROBLEM_AND_PROOF.md`](../proof/PROBLEM_AND_PROOF.md).
- [`../verification/`](../verification/).
- [`../audits/public_safe_reports/MATHEMATICAL_AUDIT.md`](../audits/public_safe_reports/MATHEMATICAL_AUDIT.md).
