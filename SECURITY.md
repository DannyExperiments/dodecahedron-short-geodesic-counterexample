# Security policy

Please report suspected credential exposure, private-path leakage, unsafe
workflow behavior, archive-integrity failure, or verifier tampering privately
to the repository owner before opening a public issue.

Every workflow action is pinned to an immutable commit SHA. Checkout, Python
setup, and artifact upload use GitHub-maintained actions. PDF reconstruction
uses the third-party `xu-cheng/latex-action`, pinned in `pdf.yml`; it is an
explicitly approved private-CI dependency that provisions and runs TeX on the
GitHub-hosted runner.

That pinned CI dependency is distinct from local-machine policy. Repository
verification scripts use the existing standard-library Python interpreter and
do not fetch or install project packages. No unpinned action, new local binary,
or local dependency fetch is authorized by this repository.
