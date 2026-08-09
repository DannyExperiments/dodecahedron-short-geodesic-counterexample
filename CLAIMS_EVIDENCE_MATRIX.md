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
| A distinct second explicit witness also refutes Conjecture 3.2 | `verification/src/independent/verify_counterexample.py`; expected face path `0 -> 5 -> 6 -> ...`, endpoint path `0-19-3`, length about `20.5866` | exact Python-3.11 CI replay | independent corroboration of the universal negation, not a relabeling of the headline witness |
| The published `A0`/distance-two census zero is erroneous under the printed conditions | exact length and angle-sector checks; all core rows above; source pages 506 and 515 | `evidence/CENSUS_RECONCILIATION.md` | omission vs misclassification vs reporting mechanism remains unknown |
| No earlier public counterexample was located through 2026-08-09 | three independent public-source priority lanes; literature and architecture reports | apparently new after documented search, moderate confidence | negative search does not establish absolute priority or first discovery |
| The current citation-repaired TeX and PDF are source-matched | private CI run `31292333118` at exact source commit `2590ba98890e71ec1067d2a69118b4b5ffd92490` | four-page artifact passed page-by-page visual and private-text preflight | public PDF badge remains withheld until the workflow passes on public `main` and is anonymously click-tested |
| A stronger all-length classification holds | **not asserted** | none accepted | explicitly excluded |
| The headline theorem is formally verified | **not asserted** | feasibility packet only | no Lean/Aristotle badge |

## Computational classification

The exact verifier is currently load-bearing for efficient checking of the
finite sign and incidence table. The paper gate requires those exact formulas
to be exposed in a human-readable proof so that the computation is a
reproducibility certificate rather than an opaque search. Neither verifier
performs heuristic search for the witness or uses floating point to certify a
mathematical predicate.
