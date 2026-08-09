Formalize the exact finite counterexample certificate in the attached packet
in Lean 4 with pinned mathlib dependencies.

Read every packet file first. The target is not an informal exploration. The
deliverable must kernel-check a theorem whose statement matches the packet's
`FORMALIZATION_TARGET.md` and whose dependencies are explicit.

Requirements:

1. Define the finite dodecahedral face/edge data and prove graph distance two.
2. Encode exact arithmetic in `Q(sqrt(5))` without floating-point decisions.
3. Check all fifteen open-edge crossing pairs and their strict order.
4. Check absence of every intermediate collinear vertex occurrence.
5. Prove the exact source-frame identity and strict branch conditions needed
   for `beta-alpha=2*pi/5`.
6. Export one theorem packaging the literal witness as a counterexample to the
   exact formalized conjecture statement.
7. If the full source-angle semantic bridge is too large, return the strongest
   exact kernel completed and name the first unformalized inference. Do not
   disguise a partial theorem as the headline theorem.
8. Use no `sorry`, `admit`, unsafe shortcut, unapproved axiom, or
   theorem-shaped placeholder.
9. Include the pinned toolchain, lake files, dependency lock, clean build log,
   `#print axioms` output for every exported theorem, a theorem-scope mapping,
   and a SHA-256 ledger.

Return exactly one downloadable ZIP containing all sources and verification
records.

