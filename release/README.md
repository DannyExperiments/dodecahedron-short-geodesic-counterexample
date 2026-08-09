# Release staging

This directory contains the deterministic public evidence bundle, its hash,
the Version 1.0.0 asset ledger, and the remaining release controls. It is not
yet a published release.

Before release:

The mathematical, priority, manuscript, privacy, authorship, disclosure, and
license decisions are frozen. The remaining sequence is: merge the audited
private branch, verify the private default branch, obtain the owner's final
visibility action, rerun and anonymously inspect public-main CI and badges,
protect `main`, publish the immutable Version 1.0.0 asset set, and only then
deposit and record a DOI.

`EVIDENCE_BUNDLE.zip` is a deterministic, sanitized subset. It contains the
current exact-source private-CI PDF and does not contain private evidence or
third-party source files.
