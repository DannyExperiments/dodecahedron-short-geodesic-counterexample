# Claims–evidence matrix

| Public claim | Primary support | Independent support | Current boundary |
|---|---|---|---|
| The headline face word is a legal dodecahedral unfolding | `proof/PROBLEM_AND_PROOF.md`; canonical exact verifier | two hostile mathematical audits | no bounded-search inference |
| All 15 headline-witness crossings occur in strict order and in open edges | exact crossing table; `verification/src/canonical/verify_candidate.py` | two hostile mathematical audits | finite exact arithmetic, no floating-point decisions |
| The headline witness has no intermediate vertex hit | canonical exhaustive exact collinearity check | two hostile mathematical audits | repeated face occurrences are included |
| The headline endpoints have graph distance exactly 2 | explicit `0-16-2` path plus nonadjacency | canonical verifier; hostile audits | graph distance, not unfolded Euclidean distance |
| The trajectory is source type `A0` | Figure-8 ray transport and `-S0=eta^2*S1` | source-frame verifier; hostile audit | terminal tangent is reversed; no extra `alpha` restriction |
| Self-intersections do not invalidate shortness | source definition and local Euclidean chart argument | hostile audit | no simplicity condition is imported |
| The witness refutes Fuchs Conjecture 3.2 | conjunction of all rows above | two independent hostile mathematical audits | priority/current status remains separate |
| The independent verifier encodes the same physical headline witness under relabeling | exact vertex/face relabeling in `verification/src/independent/verify_counterexample.py`; mapped face path, crossed edges, endpoints, and graph path | exact Python-3.11 replay; raw square `118+189*phi`, side-square `3-phi`, normalized square `85+137*phi` | independent implementation/replay, not an additional witness; raw length `20.5866...` becomes edge-normalized length `17.512014631639...` |
| The published `A0`/distance-two census zero is erroneous under the printed conditions | exact length and angle-sector checks; all core rows above; source pages 506 and 515 | `evidence/CENSUS_RECONCILIATION.md` | omission vs misclassification vs reporting mechanism remains unknown |
| No earlier public counterexample was located through 2026-08-09 | three independent public-source priority lanes; literature and architecture reports | apparently new after documented search, moderate confidence | negative search does not establish absolute priority or first discovery |
| The unit-corrected manuscript distinguishes squared value `306.670656458736...` from length `17.512014631639...` | exact canonical verifier, repaired proof/TeX, and exact-source private-CI PDF | independent HOLD supplied the exact correction; private-CI run `31297278395`; four-page visual/text/metadata preflight; public-main PDF workflow pass | immutable Version 1.0.0 and DOI archive published with exact file parity |
| A stronger all-length classification holds | **not asserted** | none accepted | explicitly excluded |
| Minimum graph distance and ordered shared edges | **Lean-checked** | [graph certificate](formalization/DodecahedronWalk.lean) | combinatorial portion of the witness |
| The full surface geodesic theorem is formally verified | **open** | [formalization status](formalization/README.md) | unfolding, crossing positions and endpoint angles remain |

## Computational classification

The exact verifier is currently load-bearing for efficient checking of the
finite sign and incidence table. The paper gate requires those exact formulas
to be exposed in a human-readable proof so that the computation is a
reproducibility certificate rather than an opaque search. Neither verifier
performs heuristic search for the witness or uses floating point to certify a
mathematical predicate.
