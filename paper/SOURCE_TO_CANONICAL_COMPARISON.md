# Source-to-canonical comparison

The source candidate `manuscript.tex` was compared textually with the frozen
core certificate, exact verifier outputs, mathematical audit, and census
reconciliation. A subsequent hostile source-level audit passed the manuscript
against those same canonical materials with high confidence. Neither source
comparison nor source audit replaces a PDF build and visual preflight; the
current exact-source artifact has now passed both.

| Manuscript item | Canonical evidence | Scope result |
|---|---|---|
| Fuchs Conjecture 3.2 and source type `A0` | `ORIGINAL_PROBLEM.md`; `proof/PROBLEM_AND_PROOF.md` | preserved |
| endpoint-ray convention and reversed terminal tangent | canonical source-frame verifier | preserved |
| outward-oriented 12-face model | canonical verifier source | reproduced |
| 16-term face-occurrence word | frozen certificate | exact |
| 15 crossed physical edges | frozen certificate | exact |
| endpoint displacement in `Q(sqrt(5))[eta]` | canonical verifier | exact |
| all 15 crossing and edge parameters | canonical verifier | reproduced |
| strict crossing order and open-edge crossings | canonical verifier | preserved |
| no intermediate developed vertex | canonical verifier | preserved |
| graph distance `2` through `0-16-2` | frozen certificate | preserved |
| exact source identity `-S0=eta^2*S1` | source-frame verifier | preserved |
| squared edge-unit length `(307+137 sqrt(5))/2`, approximately `306.670656458736` | canonical verifier | preserved |
| edge-unit length `sqrt((307+137 sqrt(5))/2)`, approximately `17.512014631639` | canonical verifier | preserved |
| three transverse self-intersections | source-frame verifier | explicitly disclosed |
| published census zero is erroneous under printed conditions | `evidence/CENSUS_RECONCILIATION.md` | qualified exactly |
| historical enumeration failure mechanism | unavailable | stated unknown |
| all-length M10 classification | not proved | explicitly excluded |
| novelty and historical priority | three independent public-source priority lanes through 2026-08-09 | apparently new after documented search, moderate confidence; no absolute-priority claim |

The source candidate contains no author entry, no M10 state count, and no
claim of formal verification, peer review, immutable GitHub release
publication, or DOI deposit.

After the mathematical comparison, the Fuchs 2009 series number was corrected
to `MPIM Preprint Series 2009 (91)` and an explicit Fuchs 2016 source was added
for the sentence permitting self-intersections. These are source-supported
citation repairs only; the theorem, certificate, and proof are unchanged. That
superseded source rebuilt in pinned private CI run `31292333118`; that
four-page artifact passed its historical preflight. The current unit-corrected
source then rebuilt in pinned private CI run `31297278395` from exact source
tree `7edd8df23e6a90174aa7cc67cb14195d1b089c5d`. Its returned four-page PDF
passed exact hash, visual, extracted-text, metadata, and private-text
preflight.
