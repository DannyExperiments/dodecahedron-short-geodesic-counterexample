# Manuscript production prompt

Write the frozen core counterexample as a concise, rigorous, self-contained
mathematical research paper. Read `ORIGINAL_PROBLEM.md`,
`proof/PROBLEM_AND_PROOF.md`, `CLAIMS_EVIDENCE_MATRIX.md`,
`CLAIM_SCOPE_AND_LIMITATIONS.md`, the public-safe mathematical audit, and both
exact verifier sources before writing.

Preserve the mathematics exactly. Do not import the excluded all-length
finite-state classification, any state count, or any seed-classification
claim.

## Format

- Use `amsart` with `a4paper` and one-inch margins.
- Keep the title brief and descriptive.
- Use an abstract of at most six sentences.
- Use section headings and paragraph breaks sparingly.
- Do not add an author entry; authorship is supplied later by the human.
- Use display math only where it improves readability.
- Supply `manuscript.tex`, `manuscript.pdf`, and `references.bib`.

## Page-one requirement

Identify Dmitry Fuchs, Conjecture 3.2, Arnold Mathematical Journal 7 (2021),
493–517, DOI `10.1007/s40598-020-00170-8`. Explain in plain language that the
conjecture excludes source-type-`A0` short dodecahedral geodesics joining
vertices at graph distance two and that the paper gives an explicit
counterexample.

## Mathematical requirements

1. Define shortness, graph distance, the Figure-8 endpoint rays, and the
   reversed terminal tangent exactly.
2. State that for pentagons source type `A0` is exactly
   `beta-alpha=2*pi/5`, with no additional restriction on `alpha`.
3. Give the full outward-oriented dodecahedron face list.
4. Give the literal sixteen-face word and all fifteen crossed edges.
5. Define the exact coordinate ring and reflected development rule.
6. Include the exact crossing table and prove all strict sign/order claims.
7. Prove exhaustive absence of an intermediate developed vertex occurrence.
8. Prove graph distance two.
9. Prove `-S0=eta^2*S1` with strict branch inequalities.
10. Discuss the three transverse self-intersections and why they do not
    violate the source definition or local geodesicity.
11. Give the exact squared length, its numerical value, and the approximate
    edge-unit length; never approximate the squared quantity by its square
    root.
12. State that the witness satisfies every printed length-`<120` census
    condition and therefore makes the published `A0`/distance-two zero
    erroneous under those conditions.  State separately that the historical
    implementation or reporting failure mechanism is unknown.

Treat the verifiers as exact reproducibility artifacts, not as a substitute
for a readable proof. Use only the priority language supplied after the live
literature gate; until then write no novelty or first-solution claim.

Return one ZIP containing the TeX, PDF, bibliography, exact unchanged
verifiers, build instructions and logs, PDF preflight, source-to-manuscript
comparison, claim-scope file, manifest, and per-file SHA-256 ledger.

The repository now contains a source candidate.  If this prompt is used for a
repair, preserve every theorem statement and exact invariant unless a hostile
audit supplies a specific correction.  Do not silently replace the source.
