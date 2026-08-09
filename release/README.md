# Release staging

This directory contains the deterministic public evidence bundle, its hash,
the Version 1.0.0 asset ledger, and the remaining release controls. It is not
yet a published release.

Before release:

The mathematical counterexample and priority scope remain frozen, but the
manuscript and release artifact set are on a private repair hold. The required
sequence is: rebuild the unit-corrected TeX in authorized private CI, download
and inspect the exact PDF, rebuild every PDF-dependent bundle and ledger, rerun
private verification, and only then return to visibility/release decisions.

`EVIDENCE_BUNDLE.zip` is currently stale because it contains the superseded
PDF/source pair. It remains sanitized but is not a release candidate and must
be rebuilt after the corrected private-CI PDF is integrated.
