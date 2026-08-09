# PDF preflight

```text
PDF_FILE: ABSENT_FROM_SOURCE_ONLY_TREE
FIRST_REPAIRED_PRIVATE_CI_RUN: 31290454927
FIRST_ARTIFACT_PAGE_COUNT: 4
FIRST_ARTIFACT_PAGE_SIZE: A4
FIRST_ARTIFACT_OPENABLE: PASS
FIRST_ARTIFACT_SEARCHABLE: PASS
FIRST_ARTIFACT_CLIPPING_OR_OVERLAP: PASS
FIRST_ARTIFACT_EQUATION_VISUAL_CHECK: PASS
LAYOUT_REPAIR_AFTER_INSPECTION: REFERENCES_PAGINATION_ONLY
FINAL_EXACT_ARTIFACT: PENDING_REBUILD
VERDICT: PENDING_FINAL_EXACT_ARTIFACT
```

The first repaired private artifact opened and rendered cleanly on four A4
pages.  Page-by-page inspection found no clipping, overlap, or malformed
equations, but the two references were isolated on a sparse fourth page.  A
nonsemantic pagination repair was therefore applied.  No PDF is included in
this source-only candidate until that exact repaired source rebuilds and every
resulting page passes the final visual gate.
