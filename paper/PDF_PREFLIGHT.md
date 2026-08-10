# PDF preflight

```text
CURRENT_SOURCE_PDF_REBUILD: PASS_PRIVATE_CI
CURRENT_SOURCE_VISUAL_PREFLIGHT: PASS_ALL_4_PAGES
CURRENT_SOURCE_PDF_PARITY: PASS_EXACT_SOURCE
CURRENT_RELEASE_VERDICT: DOI_DEPOSITED
CURRENT_PDF_FILE: paper/manuscript.pdf
CURRENT_ARTIFACT_VERDICT: PASS_EXACT_SOURCE_PRIVATE_CI
UNIT_REPAIR: SQUARED_VALUE_306_670656458736_VS_LENGTH_17_512014631639
FINAL_EXACT_SOURCE_TREE: 7edd8df23e6a90174aa7cc67cb14195d1b089c5d
FINAL_EXACT_SOURCE_COMMIT: 825b394cf0b0d9ad551d9edb1413840081a5af5b
FINAL_EXACT_WORKFLOW_RUN: 31297278395
FINAL_EXACT_WORKFLOW_JOB: 93204339587
FINAL_ARTIFACT_ID: 9033381151
FINAL_ARTIFACT_ZIP_SHA256: d7c53ef2d4ddbea11f6f4b61e7a211454e59a6e094616963bd0412eb08d93c3a
FINAL_PDF_SHA256: 3a5e2f2046ee6b4cab5d9ea74e5f262d703970fe8fc8c9f7d5e0895a2bc3a042
FINAL_ARTIFACT_PAGE_COUNT: 4
FINAL_ARTIFACT_PAGE_SIZE: A4
FINAL_ARTIFACT_OPENABLE: PASS
FINAL_ARTIFACT_SEARCHABLE: PASS
FINAL_ARTIFACT_CLIPPING_OR_OVERLAP: PASS
FINAL_ARTIFACT_EQUATION_VISUAL_CHECK: PASS
FINAL_ARTIFACT_PRIVATE_TEXT_SCAN: PASS
FINAL_ARTIFACT_ENCRYPTED: NO
FINAL_ARTIFACT_FORMS: NONE
FINAL_ARTIFACT_JAVASCRIPT: NO
FINAL_ARTIFACT_AUTHOR_METADATA: BLANK
FINAL_ARTIFACT_TITLE_METADATA: BLANK
FONT_EMBEDDING: NOT_INDEPENDENTLY_CHECKED
PUBLIC_MAIN_COMMIT: ea9c20f27fa2e9fa98d5fb055aa17fe5939b40a7
PUBLIC_MAIN_PDF_WORKFLOW_RUN: 31298395841
PUBLIC_DEFAULT_BRANCH_BADGE: ACTIVE_PASSING_ANONYMOUSLY_TESTED
IMMUTABLE_RELEASE_TAG: v1.0.0
IMMUTABLE_RELEASE_COMMIT: 7b403decdc9317f6ba3dc2c4a91243a0bf0c9ff9
VERSION_DOI: 10.5281/zenodo.21875076
DOI_FILE_PARITY: PASS_ALL_6_ASSETS
```

The unit-corrected exact source rebuilt in the pinned private workflow. The
download ZIP and integrated PDF match the recorded hashes. All four A4 pages
were rendered at 150 dpi and inspected individually. The repaired abstract on
page one visibly distinguishes the squared value `306.670656458736` from the
length `17.512014631639`; equation (7) on page three also labels the exact
squared length and its square root correctly. No clipping, overlap, malformed
equation, broken glyph, or unreadable reference was found. Page four contains
the three references with normal blank remainder and is acceptable. Extracted
text and metadata contain no local absolute path, private chat URL, email
address, internal attachment identifier, placeholder, or author identity.

The private-CI preflight alone did not authorize a public badge. The PDF
workflow later passed on public `main`, and both its badge image and target were
anonymously click-tested before activation. The subsequent immutable Version
1.0.0 release and DOI deposit are separately recorded and did not alter the
PDF. Neither the workflow badge nor the DOI implies peer review or formal
verification.
