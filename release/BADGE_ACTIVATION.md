# Badge activation gate

Do not display a green badge until the corresponding workflow exists and has
passed on the default branch of the actual GitHub repository.

After the clean repository is created at the approved final slug, add these
directly under the README title only after click-testing both image and target:

```markdown
[![Verify public candidate](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/verify.yml)
[![Replay exact certificate](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/replay.yml/badge.svg)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/dodecahedron-short-geodesic-counterexample/actions/workflows/pdf.yml)
```

The retained PDF passed only for a superseded source and is stale after the
citation repairs. Display the PDF badge only after the current exact source
cleanly rebuilds, receives a new visual preflight, then passes on public `main`
with both image and target anonymously click-tested.
Add a Lean badge only after a scope-matched theorem rebuilds without
placeholders or unsafe axioms. Label a partial result exactly, for example
`Partial exact-witness Lean check`; never write `Lean verified` for a partial
kernel.

Add the DOI badge only after an immutable release is deposited, the DOI
resolves, and the archived hashes match the GitHub release.
