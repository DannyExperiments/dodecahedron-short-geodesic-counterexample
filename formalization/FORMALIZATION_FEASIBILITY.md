# Formalization feasibility and dependency report

## Verdict

```text
HEADLINE_FORMALIZATION_FEASIBLE: YES
CONFIDENCE: MODERATE_TO_HIGH
EXPECTED_DIFFICULTY: MODERATE
SMALLEST_MEANINGFUL_KERNEL: finite exact witness certificate
CURRENT_FORMALIZATION_STATUS: NOT_ATTEMPTED
```

The result is unusually suitable for formalization: the witness, face list,
crossing sequence, and algebraic data are finite and explicit. The main cost
is encoding exact arithmetic in `Q(sqrt(5))` and connecting the algebraic
certificate to the source's endpoint-angle convention.

## Recommended dependency layers

1. **Combinatorial dodecahedron.** Define the 20 vertices and 12 cyclic faces;
   prove the 30-edge `{5,3}` incidence data and the graph distance from `0` to
   `2` is exactly two.
2. **Exact quadratic field.** Represent `a+b*sqrt(5)` with rational `a,b`,
   prove a certified sign procedure, and define the two-coordinate plane
   algebra `A+B*eta` with `eta^2=phi*eta-1`.
3. **Development.** Define the 16 face occurrences and their exact placements;
   prove matching shared edges and opposite-side centroids.
4. **Crossing certificate.** Check the 15 displayed `(t,s)` pairs, strict
   order, and open-edge inequalities.
5. **Shortness.** Enumerate every vertex occurrence and prove that only the
   start at parameter zero and endpoint at parameter one are collinear.
6. **Source frame.** Define `S0`, `S1`, and `Z`; prove the strict sector signs
   and `-S0=eta^2*S1`.
7. **Counterexample theorem.** Package the previous results into the exact
   negation of the source conjecture.

## Lean strategy

Use pinned Lean and mathlib versions. The algebraic sign obligations can be
reduced to rational inequalities after squaring only when the signs of the
rational coefficients are tracked explicitly. Avoid floating-point
evaluation. The finite tables should be data definitions proved with
`native_decide`, `norm_num`, or explicit reflection only after confirming
that the generated theorem has no `sorry`, `admit`, unsafe declaration, or
unapproved axiom.

The source-angle semantics are the most delicate scope bridge. A partial Lean
artifact proving only the finite algebraic and graph certificate must be
labeled `Partial exact-witness Lean check`, not `Lean verified`.

## Aristotle strategy

Submit the normalized theorem and dependency packet in `aristotle/`. Ask first
for the finite exact kernel. If the full endpoint-angle semantics time out,
split the request into the combinatorial/crossing certificate and the
source-frame lemma. A dashboard status is not evidence; only a returned,
rebuildable archive counts.

## Acceptance checklist

- pinned Lean toolchain and exact mathlib commit;
- no `sorry`, `admit`, unsafe declarations, or theorem-shaped placeholders;
- clean rebuild from a fresh directory;
- `#print axioms` on the exported theorem;
- statement-scope comparison against `proof/PROBLEM_AND_PROOF.md`;
- independent review of every definition translating source geometry; and
- badge label matching the exact formalized scope.

