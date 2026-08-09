# Build status

```text
SOURCE_PRESENT: YES
SOURCE_FILE: manuscript.tex
BIBLIOGRAPHY_PRESENT: YES
CURRENT_SOURCE_PDF_REBUILD: PENDING
CURRENT_SOURCE_VISUAL_PREFLIGHT: PENDING
CURRENT_SOURCE_PDF_PARITY: NOT_ESTABLISHED
HISTORICAL_PDF_PRESENT: YES
HISTORICAL_PDF_SHA256: 93acb2831ca1f52129a78940d6e67aa1f30d765457bb8680fbc0b97b1c41659d
HISTORICAL_PDF_PAGE_COUNT: 3
HISTORICAL_PDF_PAGE_SIZE: A4
HISTORICAL_PDF_STATUS: STALE_AFTER_SOURCE_CORRECTION
RELEASE_BADGE_ELIGIBLE: NO
```

No compile or visual preflight of the current citation-repaired source was
performed in this reconciliation pass.

A first private CI compile on 2026-08-09 reached TeX and exposed one
nonmathematical omission: the manuscript used a `theorem` environment without
declaring it.  The missing `\newtheorem{theorem}{Theorem}` declaration was
added without changing the theorem statement or proof.  That repaired source
then passed private CI.  Page-by-page inspection found that the two references
occupied an otherwise blank fourth page, so a margin-safe pagination adjustment
was applied without changing the mathematical text. That superseded source
passed private workflow run `31290774033`, and its three-page artifact passed
the historical visual inspection. The bibliography number and supporting
self-intersection citation have since been corrected in the source. The
retained PDF is therefore stale; the current source must be rebuilt and
re-preflighted before any source/PDF parity or PDF-build claim is made.
