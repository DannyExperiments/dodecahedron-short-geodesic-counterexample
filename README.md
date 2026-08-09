# A short dodecahedral geodesic at graph distance two

[Paper production status](paper/README.md) ·
[Exact problem and certificate](proof/PROBLEM_AND_PROOF.md) ·
[Mathematical audit](audits/public_safe_reports/MATHEMATICAL_AUDIT.md) ·
[Reproduce](REPRODUCIBILITY.md) ·
[Formalization status](formalization/README.md) ·
[Citation](CITATION.cff)

Dmitry Fuchs's Conjecture 3.2 asserts that a short geodesic of source type
`A0` on the regular dodecahedron cannot join vertices at graph distance two.
Here *short* means that the geodesic joins two vertices and contains no other
dodecahedral vertex in its interior.

The assertion is false: the frozen candidate gives an explicit legal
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

The candidate has passed one independent hostile mathematical audit and is
supported by two independent exact encodings. A documented public-source
priority scan through August 9, 2026 found no earlier counterexample, with only
moderate-low novelty confidence and no absolute-priority claim. This repository
is therefore a **private public-candidate skeleton**, not a public release.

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

The public-candidate headline is only the literal counterexample above. A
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
| Mathematical audit | One hostile pass with high confidence; exact replay corroborated |
| Current literature and priority | Documented scan through 2026-08-09; no earlier counterexample located; moderate-low confidence; no absolute-priority claim |
| Manuscript | Core-only TeX source hostile-audited `PASS`; not compiled; PDF absent |
| Lean/Aristotle | Feasibility packet prepared; no kernel-checked theorem |
| Public release | Not authorized |

The exact verifiers use only Python's standard library. They perform finite
arithmetic in `Q(sqrt(5))[eta]/(eta^2-phi*eta+1)` and do not use floating point
for any certification decision. See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Repository map

- [`proof/`](proof/) — exact source problem and complete finite certificate.
- [`verification/`](verification/) — two independent exact verifier
  implementations and expected outputs.
- [`audits/`](audits/) — sanitized audit status and public-safe report.
- [`paper/`](paper/) — core-only manuscript source, production instructions,
  hostile-audit prompt, and bibliography; no PDF is represented as complete.
- [`formalization/`](formalization/) — Lean/Aristotle feasibility and exact
  request packet.
- [`release/`](release/) — deterministic evidence bundle and release gates.
- [`scripts/`](scripts/) — scope, privacy, checksum, and replay checks.

## Automation badges

The repository includes workflows for integrity/privacy verification and exact
certificate replay. Their badges are deliberately withheld until the clean
repository exists on GitHub and both workflows pass on its default branch.
The PDF and Lean badges are also withheld: there is not yet a final PDF or a
scope-matched Lean theorem. Activation instructions are in
[`release/BADGE_ACTIVATION.md`](release/BADGE_ACTIVATION.md).

## Authorship and AI disclosure

The intended repository author identity is `DannyExperiments`, matching the
existing proof repositories. AI systems assisted discovery, proof checking,
literature-search preparation, manuscript preparation, and repository
assembly. No AI system is proposed as an author. See
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md) and [`PROVENANCE.md`](PROVENANCE.md).
