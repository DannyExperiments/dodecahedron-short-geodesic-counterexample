# A short dodecahedral geodesic at graph distance two

<!--
Activate these badges only after the named workflows pass on public `main`
and both the badge image and target are anonymously click-tested:

[![Verify public evidence](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/verify.yml)
[![Replay exact certificate](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/pdf.yml)

No Lean badge is authorized: no scope-matched theorem is kernel checked.
-->

[Paper PDF](paper/manuscript.pdf) ·
[TeX source](paper/manuscript.tex) ·
[Exact problem and certificate](proof/PROBLEM_AND_PROOF.md) ·
[Mathematical audit](audits/public_safe_reports/MATHEMATICAL_AUDIT.md) ·
[Literature and priority audit](audits/public_safe_reports/LITERATURE_PRIORITY_AUDIT_2026-08-09.md) ·
[Reproduce](REPRODUCIBILITY.md) ·
[Evidence bundle](release/EVIDENCE_BUNDLE.zip) ·
[Formalization status](formalization/README.md) ·
[Release notes](release/RELEASE_NOTES_v1.0.0.md) ·
[Citation](CITATION.cff)

**Private candidate status:** the unit-corrected source was rebuilt in pinned
private CI, and the exact returned PDF passed hash, text, metadata, and
page-by-page visual preflight. The PDF-dependent evidence bundle and checksum
ledgers have been regenerated. Public visibility, public-`main` CI, badge
activation, release publication, and DOI deposit remain separate human gates.

Dmitry Fuchs's Conjecture 3.2 asserts that a short geodesic of source type
`A0` on the regular dodecahedron cannot join vertices at graph distance two.
Here *short* means that the geodesic joins two vertices and contains no other
dodecahedral vertex in its interior.

The assertion is false. This repository gives an explicit legal
sixteen-face unfolding with fifteen open-edge crossings, no intermediate
vertex hit, and endpoints at graph distance two. Exact endpoint-frame
arithmetic gives

```text
beta - alpha = 2*pi/5,
```

so the segment has source type `A0`. Its squared length in edge units is

```text
(307 + 137*sqrt(5))/2.
```

This squared value is approximately `306.670656458736`; its square root, the
edge-unit length, is approximately `17.512014631639`.

The construction has passed two independent hostile mathematical audits and a
separate hostile source-level manuscript audit. The repository also preserves
an independently written `Z[zeta_5]` encoding of the **same physical headline
witness under an exact relabeling**. In that encoding the raw circumradius-one
coordinates give squared displacement `118+189*phi` and length about
`20.5866`; the pentagon side-square is `3-phi`, so the edge-normalized square
is exactly `85+137*phi=(307+137*sqrt(5))/2` and the edge-normalized length is
the same `17.512014631639`. It is an independent implementation and replay,
not a second witness. Three independent public-source priority lanes through
August 9, 2026 found no earlier counterexample. The permitted
classification is **apparently new after documented search, with moderate
confidence**; absolute historical priority is not claimed.

The source paper reports an exhaustive census of 3,750 qualifying geodesics
of length below 120 and a zero in the source-type-`A0`, graph-distance-two
cell.  The witness has length about `17.512`, lies strictly inside the stated
initial-angle sector, and satisfies every other printed census condition.
The published zero is therefore a census omission, misclassification, or
reporting error.  The historical implementation mechanism is unknown because
the original program and raw list are unavailable; that uncertainty does not
affect the exact counterexample.  See
[`evidence/CENSUS_RECONCILIATION.md`](evidence/CENSUS_RECONCILIATION.md).

## Literal certificate

The face-occurrence word is

```text
1, 3, 11, 8, 6, 5, 1, 3, 11, 10, 8, 6, 4, 5, 2, 1.
```

It begins at vertex `0` and ends at vertex `2`. The fifteen crossed physical
edges are

```text
2-16, 3-13, 7-11, 5-19, 4-14,
0-8, 2-16, 3-13, 7-15, 7-19,
5-19, 5-14, 12-14, 0-12, 0-16.
```

The dodecahedral one-skeleton has the path `0-16-2`, while `0` and `2` are
not adjacent. Thus their graph distance is exactly two.

## Scope

The headline result is only the literal counterexample above. A
separate all-length finite-state classification was explored during discovery
but is excluded because one proposed seed lemma is false and its replacement
has not passed a complete independent geometric audit. See
[`RESEARCH_BOUNDARY.md`](RESEARCH_BOUNDARY.md).

The source is:

> Dmitry Fuchs, *Billiard Trajectories in Regular Polygons and Geodesics on
> Regular Polyhedra*, Arnold Mathematical Journal **7** (2021), 493–517,
> [doi:10.1007/s40598-020-00170-8](https://doi.org/10.1007/s40598-020-00170-8).

The source convention is load-bearing: Figure 8 defines the oriented endpoint
rays and the terminal angle uses the reversed terminal tangent. Printed page
506 states that type `A0` is characterized by
`beta-alpha=2*pi/5`, with no additional restriction on `alpha`.

## Verification and current gates

| Gate | Status |
|---|---|
| Literal face path and exact crossing arithmetic | Frozen and replayable |
| Source-frame/type calculation | Frozen and replayable |
| Mathematical audit | Two independent hostile passes with high confidence plus a hostile source-level manuscript pass; exact replay corroborated |
| Current literature and priority | Three independent lanes through 2026-08-09; apparently new after documented search, moderate confidence; no absolute-priority claim |
| Manuscript | Unit-corrected TeX and exact-source private-CI PDF frozen; four-page visual, text, metadata, and privacy preflight passed |
| Lean/Aristotle | Feasibility packet prepared; no kernel-checked theorem |
| Release status | `PUBLIC_CANDIDATE_PASS_VISIBILITY_PENDING`; no public action, badge, immutable release, or DOI is claimed |

The exact verifiers use only Python's standard library. They perform finite
arithmetic in `Q(sqrt(5))[eta]/(eta^2-phi*eta+1)` and do not use floating point
for any certification decision. See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Repository map

- [`proof/`](proof/) — exact source problem and complete finite certificate.
- [`verification/`](verification/) — two exact encodings of the same headline
  witness under relabeling, with expected outputs and explicit normalization.
- [`audits/`](audits/) — sanitized audit status and public-safe reports.
- [`paper/`](paper/) — current core-only manuscript TeX and exact-source PDF,
  build/preflight records, hostile-audit prompt, and bibliography.
- [`formalization/`](formalization/) — Lean/Aristotle feasibility and exact
  request packet.
- [`release/`](release/) — deterministic evidence bundle and release gates.
- [`scripts/`](scripts/) — scope, privacy, checksum, and replay checks.

## Automation badges

The repository includes workflows for integrity/privacy verification, exact
certificate replay, and PDF reconstruction. Their badges remain deliberately
withheld until the corresponding workflows pass on the public default branch
and are anonymously click-tested. The Lean badge is withheld because there is
no scope-matched kernel theorem. Activation instructions are in
[`release/BADGE_ACTIVATION.md`](release/BADGE_ACTIVATION.md).

## Authorship and AI disclosure

The repository author identity is `DannyExperiments`, matching the existing
proof repositories. AI systems assisted discovery, proof checking,
literature-search preparation, manuscript preparation, and repository
assembly. No AI system is proposed as an author. See
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md) and [`PROVENANCE.md`](PROVENANCE.md).
