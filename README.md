# A short dodecahedral geodesic at graph distance two

[![Verify public evidence](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/verify.yml)
[![Replay exact certificate](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/pdf.yml)
[![Partial Lean graph certificate](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/lean.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21875076.svg)](https://doi.org/10.5281/zenodo.21875076)

The [partial Lean certificate](formalization/DodecahedronWalk.lean) proves that the minimum graph-walk length from vertex 0 to vertex 2 is exactly two. It also checks all fifteen shared edges along the sixteen face visits. The unfolding, crossing positions and angle classification are proved in the paper.

[Paper PDF](paper/manuscript.pdf) ·
[TeX source](paper/manuscript.tex) ·
[Exact problem and certificate](proof/PROBLEM_AND_PROOF.md) ·
[Mathematical audit](audits/public_safe_reports/MATHEMATICAL_AUDIT.md) ·
[Literature and priority audit](audits/public_safe_reports/LITERATURE_PRIORITY_AUDIT_2026-08-09.md) ·
[Reproduce](REPRODUCIBILITY.md) ·
[Evidence bundle](release/EVIDENCE_BUNDLE.zip) ·
[Formalization status](formalization/README.md) ·
[Release notes](release/RELEASE_NOTES_v1.0.0.md) ·
[Version 1.0.0](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/releases/tag/v1.0.0) ·
[DOI deposit](release/DOI_DEPOSIT.md) ·
[Citation](CITATION.cff)

**Public evidence status:** the immutable Version 1.0.0 release targets commit
`7b403decdc9317f6ba3dc2c4a91243a0bf0c9ff9` and was published on
2026-08-10 after the integrity/privacy, exact-certificate replay, and PDF
reconstruction workflows passed for that commit. Its six audited assets are
archived at the [version DOI](https://doi.org/10.5281/zenodo.21875076), with
[concept DOI](https://doi.org/10.5281/zenodo.21875075); all six Zenodo files
match the immutable GitHub release assets byte for byte. The release tag,
assets, theorem, manuscript, PDF, verifier data, and scope are unchanged by
this post-release metadata update, and the frozen PDF retains its page-by-page
visual preflight. An external problem-page notice remains pending.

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

## Explore the proof in 3D

![A geodesic in sixteen face visits](visualization/proof.gif)

The vertices are two graph edges apart. The certified surface geodesic has length about 17.512 edge units. The fifteen fractional intersection positions in the proof locate this exact path on a unit-edge regular dodecahedron. The transparent wireframe shows front and back together. Straightness is proved in the planar unfolding. Here “short” means that the path meets no vertex between its endpoints.

[Download the interactive 3D guide](https://raw.githubusercontent.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/main/visualization/explorer.zip). Unzip and open `explorer.html` in a browser. Drag to rotate, or use the Turn and Tilt sliders.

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
| Lean/Aristotle | Lean verifies the endpoint graph distance and ordered face itinerary. Aristotle feasibility material covers the remaining geometric target. |
| Release status | `DOI_DEPOSITED`; immutable Version 1.0.0 and the version/concept DOI pair are published and hash-verified; external notice remains pending |

The exact verifiers use only Python's standard library. They perform finite
arithmetic in `Q(sqrt(5))[eta]/(eta^2-phi*eta+1)` and do not use floating point
for any certification decision. See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Citation

Cite the immutable Version 1.0.0 archive using
[`10.5281/zenodo.21875076`](https://doi.org/10.5281/zenodo.21875076). The
collection-level identifier for all versions is
[`10.5281/zenodo.21875075`](https://doi.org/10.5281/zenodo.21875075). The root
[`CITATION.cff`](CITATION.cff) supplies the same preferred version citation to
GitHub's **Cite this repository** control.

## Repository map

- [`proof/`](proof/) — exact source problem and complete finite certificate.
- [`verification/`](verification/) — two exact encodings of the same headline
  witness under relabeling, with expected outputs and explicit normalization.
- [`audits/`](audits/) — sanitized audit status and public-safe reports.
- [`paper/`](paper/) — current core-only manuscript TeX and exact-source PDF,
  build/preflight records, hostile-audit prompt, and bibliography.
- [`formalization/`](formalization/) — the graph-walk Lean certificate, scope and the original Aristotle request.
- [`release/`](release/) — immutable release hashes, DOI-deposit record, and
  deterministic current-main evidence bundle.
- [`scripts/`](scripts/) — scope, privacy, checksum, and replay checks.

## Automation badges

The repository includes workflows for integrity/privacy verification, exact
certificate replay, and PDF reconstruction. All three passed on public `main`,
and their badge images and targets were anonymously click-tested before the
badges above were activated. The DOI badge image and both DOI targets were
also anonymously checked after deposit. The later partial Lean badge covers the graph distance and the ordered face itinerary. The original activation record is in
[`release/BADGE_ACTIVATION.md`](release/BADGE_ACTIVATION.md).

## Authorship and AI disclosure

The repository author identity is `DannyExperiments`, matching the existing
proof repositories. AI systems assisted discovery, proof checking,
literature-search preparation, manuscript preparation, and repository
assembly. No AI system is proposed as an author. See
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md) and [`PROVENANCE.md`](PROVENANCE.md).
