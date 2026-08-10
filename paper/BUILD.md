# Clean-build contract

The unit-corrected source rebuilt successfully in pinned private CI run
`31297278395`, job `93204339587`, at exact source commit
`825b394cf0b0d9ad551d9edb1413840081a5af5b` and source tree
`7edd8df23e6a90174aa7cc67cb14195d1b089c5d`. Artifact `9033381151` had
download ZIP SHA-256
`d7c53ef2d4ddbea11f6f4b61e7a211454e59a6e094616963bd0412eb08d93c3a`.
The integrated PDF has SHA-256
`3a5e2f2046ee6b4cab5d9ea74e5f262d703970fe8fc8c9f7d5e0895a2bc3a042`.
For independent reconstruction, copy only `manuscript.tex` and
`references.bib` into a fresh directory and use a current TeX Live
distribution:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
```

The release gate requires zero undefined citations/references, zero multiply
defined labels, zero overfull boxes, embedded fonts, a searchable PDF, and
page-by-page visual inspection.

The exact returned four-page A4 PDF passed page-by-page visual inspection,
text extraction, metadata inspection, and private-text scanning. The public
default-branch PDF workflow subsequently passed, and its badge was anonymously
checked before activation. The later immutable release and DOI deposit were
separate metadata gates and did not alter this source or PDF. See
`BUILD_STATUS.md` and `PDF_PREFLIGHT.md`.
