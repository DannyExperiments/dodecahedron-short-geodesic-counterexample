# Clean-build contract

The current source has not yet been rebuilt after the bibliography-number and
self-intersection-citation repairs. For independent reconstruction, copy only
`manuscript.tex` and `references.bib` into a fresh directory and use a current
TeX Live distribution:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
```

The release gate requires zero undefined citations/references, zero multiply
defined labels, zero overfull boxes, embedded fonts, a searchable PDF, and
page-by-page visual inspection.

Private workflow run `31290774033` passed for a superseded source, and its PDF
is retained as a stale historical artifact. The current source requires a clean
rebuild, source/PDF comparison, font check, and page-by-page visual preflight.
See `BUILD_STATUS.md` and `PDF_PREFLIGHT.md`.
