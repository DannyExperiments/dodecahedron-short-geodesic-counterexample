# PDF preflight

```text
CURRENT_SOURCE_PDF_REBUILD: PENDING
CURRENT_SOURCE_VISUAL_PREFLIGHT: PENDING
CURRENT_SOURCE_PDF_PARITY: NOT_ESTABLISHED
HISTORICAL_ARTIFACT_STATUS: STALE_AFTER_SOURCE_CORRECTION
CURRENT_RELEASE_VERDICT: HOLD
HISTORICAL_PDF_FILE: paper/manuscript.pdf
FIRST_REPAIRED_PRIVATE_CI_RUN: 31290454927
FIRST_ARTIFACT_PAGE_COUNT: 4
FIRST_ARTIFACT_PAGE_SIZE: A4
FIRST_ARTIFACT_OPENABLE: PASS
FIRST_ARTIFACT_SEARCHABLE: PASS
FIRST_ARTIFACT_CLIPPING_OR_OVERLAP: PASS
FIRST_ARTIFACT_EQUATION_VISUAL_CHECK: PASS
LAYOUT_REPAIR_AFTER_INSPECTION: REFERENCES_PAGINATION_ONLY
FINAL_EXACT_SOURCE_COMMIT: 512aaf206a5b079f9b5185e8b9c4f7263c76df87
FINAL_EXACT_WORKFLOW_RUN: 31290774033
FINAL_ARTIFACT_ZIP_SHA256: fa17604db6a67cac327a908795e69dbcb55292286a881b8ded581e2729c78ba6
FINAL_PDF_SHA256: 93acb2831ca1f52129a78940d6e67aa1f30d765457bb8680fbc0b97b1c41659d
FINAL_ARTIFACT_PAGE_COUNT: 3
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
HISTORICAL_VERDICT: PASS_FOR_SUPERSEDED_SOURCE_ONLY
PUBLIC_DEFAULT_BRANCH_BADGE: WITHHELD
```

The first repaired private artifact opened and rendered cleanly on four A4
pages.  Page-by-page inspection found no clipping, overlap, or malformed
equations, but the two references were isolated on a sparse fourth page.  A
nonsemantic pagination repair was therefore applied. The exact repaired source
then rebuilt on the pinned private workflow. The resulting three A4 pages were
rendered at high resolution and inspected individually; the references now fit
cleanly on page three, and no clipping, overlap, malformed equation, broken
glyph, excessive whitespace, or unreadable reference was found. Extracted text
contains no local absolute path, private chat URL, email address, placeholder,
or internal attachment identifier.

This is a historical preflight record. It does not transfer to the current
citation-repaired source. Exact-source rebuild and page-by-page visual
re-preflight are pending. Neither this record nor the retained stale PDF
authorizes public visibility, a green public badge, a DOI, a peer-review claim,
or a formal-verification claim.
