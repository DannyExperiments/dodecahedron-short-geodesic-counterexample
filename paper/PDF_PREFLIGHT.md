# PDF preflight

```text
CURRENT_SOURCE_PDF_REBUILD: PENDING_PRIVATE_CI
CURRENT_SOURCE_VISUAL_PREFLIGHT: PENDING_NEW_ARTIFACT
CURRENT_SOURCE_PDF_PARITY: NOT_ESTABLISHED_SOURCE_CHANGED
CURRENT_RELEASE_VERDICT: HOLD_UNIT_REPAIR_PDF_PENDING
CURRENT_PDF_FILE: paper/manuscript.pdf
CURRENT_ARTIFACT_VERDICT: STALE_DO_NOT_RELEASE
STALE_PDF_SHA256: 5b1f46eca24f6f3b5a6d8539aa37668dea1fe09a9e7ba12c5d63b6a1fa2f20f6
UNIT_REPAIR: SQUARED_VALUE_306_670656458736_VS_LENGTH_17_512014631639
FIRST_REPAIRED_PRIVATE_CI_RUN: 31290454927
FIRST_ARTIFACT_PAGE_COUNT: 4
FIRST_ARTIFACT_PAGE_SIZE: A4
FIRST_ARTIFACT_OPENABLE: PASS
FIRST_ARTIFACT_SEARCHABLE: PASS
FIRST_ARTIFACT_CLIPPING_OR_OVERLAP: PASS
FIRST_ARTIFACT_EQUATION_VISUAL_CHECK: PASS
LAYOUT_REPAIR_AFTER_INSPECTION: REFERENCES_PAGINATION_ONLY
FINAL_EXACT_SOURCE_COMMIT: 2590ba98890e71ec1067d2a69118b4b5ffd92490
FINAL_EXACT_WORKFLOW_RUN: 31292333118
FINAL_EXACT_WORKFLOW_JOB: 93191524686
FINAL_ARTIFACT_ZIP_SHA256: 57f3e20887a81346c90dc648c5185fe7b0c1062f96c96fe51d1001f00a9cfa2e
FINAL_PDF_SHA256: 5b1f46eca24f6f3b5a6d8539aa37668dea1fe09a9e7ba12c5d63b6a1fa2f20f6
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
PUBLIC_DEFAULT_BRANCH_BADGE: WITHHELD
```

The current source has a mathematical-units wording repair that is absent from
the embedded PDF. Consequently every historical visual result below applies
only to the superseded artifact. A new private-CI build, hash check, text and
metadata scan, and page-by-page visual inspection are pending.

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

The citation-repaired exact source then rebuilt in private CI run
`31292333118`. Its four A4 pages were independently rendered and inspected;
there is no clipping, overlap, malformed equation, broken glyph, or unreadable
reference. Page four contains the three references with normal blank remainder
and is acceptable. Extracted text and metadata contain no local absolute path,
private chat URL, email address, internal attachment identifier, or author
identity. This exact artifact replaces the historical PDF.

This private-CI preflight does not authorize public visibility, a green public
badge, a DOI, a peer-review claim, or a formal-verification claim. The PDF badge
remains withheld until the workflow passes on public `main` and both the badge
image and target are anonymously click-tested.
