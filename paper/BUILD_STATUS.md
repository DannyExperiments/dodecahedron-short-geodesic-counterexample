# Build status

```text
SOURCE_PRESENT: YES
SOURCE_FILE: manuscript.tex
BIBLIOGRAPHY_PRESENT: YES
CURRENT_SOURCE_PDF_REBUILD: PASS_PRIVATE_CI
CURRENT_SOURCE_VISUAL_PREFLIGHT: PASS
CURRENT_SOURCE_PDF_PARITY: ESTABLISHED_BY_EXACT_SOURCE_PRIVATE_CI
CURRENT_SOURCE_COMMIT: 2590ba98890e71ec1067d2a69118b4b5ffd92490
CURRENT_SOURCE_WORKFLOW_RUN: 31292333118
CURRENT_SOURCE_WORKFLOW_JOB: 93191524686
CURRENT_ARTIFACT_ZIP_SHA256: 57f3e20887a81346c90dc648c5185fe7b0c1062f96c96fe51d1001f00a9cfa2e
CURRENT_PDF_SHA256: 5b1f46eca24f6f3b5a6d8539aa37668dea1fe09a9e7ba12c5d63b6a1fa2f20f6
CURRENT_PDF_PAGE_COUNT: 4
CURRENT_PDF_PAGE_SIZE: A4
CURRENT_PDF_STATUS: EXACT_SOURCE_PRIVATE_CI_PASS
RELEASE_BADGE_ELIGIBLE: NO
```

The current citation-repaired source compiled successfully in pinned private
CI. The exact workflow artifact was downloaded, hash-checked, installed as
`paper/manuscript.pdf`, and inspected page by page. All four A4 pages are
openable and searchable, with no clipping, overlap, broken glyphs, or malformed
equations. Page four contains only the three references and ordinary blank
remainder; this is acceptable and is not a layout defect. Extracted text and
metadata contain no local path, private chat URL, email address, internal
attachment identifier, or author identity.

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
