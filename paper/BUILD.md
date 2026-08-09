# Future clean build

The repository contains `manuscript.tex`, but the source has intentionally not
been compiled in this preparation pass.  A later independent builder should
copy only `manuscript.tex` and `references.bib` into a fresh directory and use
a current TeX Live distribution:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
```

The release gate requires zero undefined citations/references, zero multiply
defined labels, zero overfull boxes, embedded fonts, a searchable PDF, and
page-by-page visual inspection.

No build has been claimed, `manuscript.pdf` is absent, and visual preflight is
`NOT_RUN`.  See `BUILD_STATUS.md` and `PDF_PREFLIGHT.md`.
