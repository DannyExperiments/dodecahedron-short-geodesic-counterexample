# Build status

```text
SOURCE_PRESENT: YES
SOURCE_FILE: manuscript.tex
BIBLIOGRAPHY_PRESENT: YES
CURRENT_SOURCE_PDF_REBUILD: PASS_PRIVATE_CI
CURRENT_SOURCE_VISUAL_PREFLIGHT: PASS_ALL_4_PAGES
CURRENT_SOURCE_PDF_PARITY: PASS_EXACT_SOURCE
UNIT_REPAIR: SQUARED_VALUE_306_670656458736_VS_LENGTH_17_512014631639
CURRENT_SOURCE_TREE: 7edd8df23e6a90174aa7cc67cb14195d1b089c5d
CURRENT_SOURCE_COMMIT: 825b394cf0b0d9ad551d9edb1413840081a5af5b
CURRENT_SOURCE_WORKFLOW_RUN: 31297278395
CURRENT_SOURCE_WORKFLOW_JOB: 93204339587
CURRENT_ARTIFACT_ID: 9033381151
CURRENT_ARTIFACT_ZIP_SHA256: d7c53ef2d4ddbea11f6f4b61e7a211454e59a6e094616963bd0412eb08d93c3a
CURRENT_PDF_SHA256: 3a5e2f2046ee6b4cab5d9ea74e5f262d703970fe8fc8c9f7d5e0895a2bc3a042
CURRENT_PDF_STATUS: PASS_EXACT_SOURCE_PRIVATE_CI_ARTIFACT
EVIDENCE_BUNDLE_STATUS: REBUILT_EXACT_SOURCE
PUBLIC_MAIN_COMMIT: ea9c20f27fa2e9fa98d5fb055aa17fe5939b40a7
PUBLIC_MAIN_PDF_WORKFLOW_RUN: 31298395841
RELEASE_BADGE_ELIGIBLE: PASS_PUBLIC_MAIN_ANONYMOUSLY_TESTED
IMMUTABLE_RELEASE_TAG: v1.0.0
IMMUTABLE_RELEASE_COMMIT: 7b403decdc9317f6ba3dc2c4a91243a0bf0c9ff9
IMMUTABLE_RELEASE_PUBLISHED_AT: 2026-08-10T14:34:27Z
VERSION_DOI: 10.5281/zenodo.21875076
DOI_FILE_PARITY: PASS_ALL_6_ASSETS
```

The unit-corrected `manuscript.tex` rebuilt in the pinned private workflow.
The downloaded artifact and integrated `paper/manuscript.pdf` match the exact
identifiers and hashes above. All four A4 pages were rendered and inspected;
the corrected abstract is visible, and visual, extracted-text, metadata, and
private-text checks passed. The PDF-dependent artifacts and ledgers were then
regenerated.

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
earlier three-page artifact became stale at that point. It was replaced by a
citation-repaired four-page artifact, which was itself superseded by the
unit-corrected exact-source artifact recorded above. The PDF reconstruction
workflow subsequently passed on public `main`, and the badge image and target
were anonymously click-tested before activation.
