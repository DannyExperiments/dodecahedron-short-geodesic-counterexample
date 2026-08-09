# Clean-build contract

The current unit-corrected source is awaiting authorized private CI. The
embedded PDF and historical build identifiers below belong to the superseded
source and must not be treated as current-source parity.

The current citation-repaired source rebuilt successfully in pinned private CI
run `31292333118` at exact source commit
`2590ba98890e71ec1067d2a69118b4b5ffd92490`. For independent reconstruction,
copy only `manuscript.tex` and `references.bib` into a fresh directory and use
a current TeX Live distribution:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
```

The release gate requires zero undefined citations/references, zero multiply
defined labels, zero overfull boxes, embedded fonts, a searchable PDF, and
page-by-page visual inspection.

The prior private-CI artifact remains at `manuscript.pdf` only as a known stale
artifact while the replacement is built. Its historical four-page preflight
does not transfer to the unit-corrected source. Public-default-branch badge
activation and human release approval remain separate gates. See
`BUILD_STATUS.md` and `PDF_PREFLIGHT.md`.
