# Build status

```text
SOURCE_PRESENT: YES
SOURCE_FILE: manuscript.tex
BIBLIOGRAPHY_PRESENT: YES
CURRENT_SOURCE_PDF_REBUILD: PENDING_PRIVATE_CI
CURRENT_SOURCE_VISUAL_PREFLIGHT: PENDING_NEW_ARTIFACT
CURRENT_SOURCE_PDF_PARITY: NOT_ESTABLISHED_SOURCE_CHANGED
UNIT_REPAIR: SQUARED_VALUE_306_670656458736_VS_LENGTH_17_512014631639
STALE_SOURCE_COMMIT: 2590ba98890e71ec1067d2a69118b4b5ffd92490
STALE_SOURCE_WORKFLOW_RUN: 31292333118
STALE_SOURCE_WORKFLOW_JOB: 93191524686
STALE_ARTIFACT_ZIP_SHA256: 57f3e20887a81346c90dc648c5185fe7b0c1062f96c96fe51d1001f00a9cfa2e
STALE_PDF_SHA256: 5b1f46eca24f6f3b5a6d8539aa37668dea1fe09a9e7ba12c5d63b6a1fa2f20f6
CURRENT_PDF_STATUS: STALE_SUPERSEDED_ARTIFACT
EVIDENCE_BUNDLE_STATUS: STALE_PENDING_REBUILT_PDF
RELEASE_BADGE_ELIGIBLE: NO
```

The unit-corrected `manuscript.tex` has not yet been rebuilt. The embedded
`paper/manuscript.pdf` is the previously preflighted artifact, but it is stale
relative to the current source and is not releasable. Authorized private CI,
artifact download/hash verification, and a new page-by-page visual/privacy
preflight are required before any exact-source PDF status can be restored.

A first private CI compile on 2026-08-09 reached TeX and exposed one
nonmathematical omission: the manuscript used a `theorem` environment without
declaring it.  The missing `\newtheorem{theorem}{Theorem}` declaration was
added without changing the theorem statement or proof.  That repaired source
then passed private CI. Page-by-page inspection found that the two references
occupied an otherwise blank fourth page, so a margin-safe pagination adjustment
was applied without changing the mathematical text. That superseded source
passed private workflow run `31290774033`, and its three-page artifact passed
the historical visual inspection. The bibliography number and supporting
self-intersection citation have since been corrected in the source. The
earlier three-page artifact became stale at that point. It has now been
replaced by the exact citation-repaired four-page artifact described above.
The PDF badge remains ineligible only because it has not yet passed and been
click-tested on the public default branch.
