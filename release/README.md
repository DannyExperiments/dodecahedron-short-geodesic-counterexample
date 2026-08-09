# Release staging

This directory contains only deterministic public evidence and release
planning. It is not a published release.

Before release:

1. complete all mathematical and literature gates;
2. freeze the exact priority language;
3. produce and compare the final TeX/PDF;
4. decide the precise formalization scope;
5. rerun all repository checks;
6. obtain human approval of authorship, license, AI disclosure, visibility,
   DOI metadata, and external notice;
7. push a clean independent history to a private GitHub repository;
8. wait for all required workflows to pass;
9. review the live private page; and only then
10. make the repository public and create an immutable release.

`EVIDENCE_BUNDLE.zip` is a deterministic, sanitized subset. It does not
contain private evidence, third-party source files, or the retained stale
historical PDF. A current PDF may be added only after exact-source rebuild and
visual re-preflight.
