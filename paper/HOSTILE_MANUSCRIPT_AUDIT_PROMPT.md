# Hostile core-manuscript audit prompt

Attach the complete core-only manuscript source package and paste the prompt
below into a fresh independent mathematical-referee session.  Keep internet
access off.  Literature and priority are separate gates.

```text
You are an adversarial mathematical referee for a proposed counterexample to
Fuchs Conjecture 3.2. INTERNET: NO. Read every file in the attached package,
beginning with READ_FIRST.md. Your job is to find the first false inference,
scope inflation, transcription error, or source-convention error. Do not
reward agreement, elegance, exact-looking arithmetic, hashes, or checker
output. Reconstruct the finite argument independently.

Audit manuscript.tex against the frozen certificate and both exact verifier
implementations. In particular:

1. Verify the 12-face outward-oriented dodecahedral complex, the 16 face
   occurrences, and all 15 shared physical edges.
2. Recompute the exact developed endpoint displacement in
   Q(sqrt(5))[eta]/(eta^2-phi*eta+1).
3. Check every displayed t_j and s_j, including exact signs,
   0<t_0<...<t_14<1, and 0<s_j<1.
4. Verify that every face-occurrence intersection has exactly the claimed
   entry and exit contacts and that all edge crossings are transverse and
   open.
5. Check the exhaustive no-intermediate-developed-vertex test. Distinguish
   this from self-intersection.
6. Verify graph distance exactly two.
7. Reconstruct Fuchs's Figure-8 endpoint rays, the reversed terminal tangent,
   the sector placement, and the identity -S0=eta^2*S1. Reject any adjacent
   ray or unsigned-angle shortcut.
8. Recompute the exact edge-normalized squared length. Verify that the
   independently written `Z[zeta_5]` implementation maps to the same physical
   witness under its stated vertex/face relabeling and that
   `(118+189*phi)/(3-phi)=85+137*phi`. Distinguish the squared value
   `306.670656458736...` from its square root `17.512014631639...`.
9. Check the three stated transverse face-interior self-intersections and the
   claim that the source's definition and Conjecture 3.2 do not impose
   simplicity.
10. Check the census paragraph narrowly: the witness meets every condition
    printed for the length-<120 census; the published A0/distance-two zero is
    therefore erroneous under those conditions; the historical software or
    tabulation failure mechanism remains unknown.
11. Confirm that no M10 all-length classification, finite-state exhaustiveness
    theorem, novelty claim, or formal-verification claim appears.
12. Audit TeX-level transcription and internal references. If a TeX engine is
    available, build from a clean temporary directory, inspect the complete
    log, render every PDF page, and report layout defects. A successful build
    is not a mathematical pass.

Required output:

MANUSCRIPT_MATHEMATICAL_VERDICT: PASS / FAIL / INCOMPLETE
FIRST_INVALID_INFERENCE: exact line or NONE
SOURCE_CONVENTION: PASS / FAIL
UNFOLDING_AND_CROSSINGS: PASS / FAIL
SHORTNESS: PASS / FAIL
GRAPH_DISTANCE: PASS / FAIL
A0_CLASSIFICATION: PASS / FAIL
LENGTH: PASS / FAIL
SELF_INTERSECTION_DISCLOSURE: PASS / FAIL
CENSUS_WORDING: PASS / FAIL
M10_SCOPE_EXCLUSION: PASS / FAIL
NOVELTY_SCOPE_EXCLUSION: PASS / FAIL
TEX_BUILD: PASS / FAIL / NOT_RUN
PDF_VISUAL_PREFLIGHT: PASS / FAIL / NOT_RUN
FIRST_LAYOUT_DEFECT: exact page/item or NONE / NOT_RUN
REPAIR_PRESERVES_HEADLINE: YES / NO / NOT_APPLICABLE
CONFIDENCE: HIGH / MODERATE / LOW

If the manuscript fails, stop at the first mathematical failure and provide
an exact repair or a literal countercertificate. If it passes, rewrite the
shortest complete proof in your own notation and list every independently
recomputed invariant. Return exactly one ZIP if you generate multiple
artifacts, with a manifest, per-member SHA-256 ledger, and replay README.
```
