# Build status

```text
SOURCE_PRESENT: YES
SOURCE_FILE: manuscript.tex
BIBLIOGRAPHY_PRESENT: YES
COMPILE_ATTEMPTED_IN_THIS_PREPARATION_PASS: YES
LAST_COMPILE_RESULT: FAILED_NONMATHEMATICAL_TEX_DECLARATION_REPAIRED_RERUN_PENDING
PDF_PRESENT: NO
PDF_VISUAL_PREFLIGHT: NOT_RUN
RELEASE_BADGE_ELIGIBLE: NO
```

The source-preparation pass itself did not compile the manuscript.  A later
private CI pass did, with the result recorded below.  A repaired clean build
must still complete, its log must be inspected, and the generated PDF must be
compared against the canonical mathematical certificate before the remaining
fields change.

A first private CI compile on 2026-08-09 reached TeX and exposed one
nonmathematical omission: the manuscript used a `theorem` environment without
declaring it.  The missing `\newtheorem{theorem}{Theorem}` declaration was
added without changing the theorem statement or proof.  The status fields
remain source-only until the repaired clean build completes.
