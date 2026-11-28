# Lean graph certificate

[DodecahedronWalk.lean](DodecahedronWalk.lean) encodes the twelve face boundaries on the twenty labeled vertices of the paper. Two vertices are adjacent when they occur consecutively in a cyclic boundary. The declaration `endpoint_distance_two` constructs the walk 0–16–2 and proves that every graph walk from 0 to 2 has length at least two. The declaration `itinerary` computes the entire ordered list of common edges for the sixteen face visits. Each consecutive pair has exactly one edge in common.

Run from the repository root with Lean 4.30.0 and Python 3:

```sh
python3 formalization/check_inputs.py
lean -DwarningAsError=true formalization/DodecahedronWalk.lean
```

The first command compares all face labels, visits and crossed edges against the public proof. The second checks both theorems and prints their axiom dependencies. The project uses Lean’s bundled standard library.

The geometric argument still requires planar developments, sign checks for the crossing positions, exclusion of intermediate vertex hits, and the endpoint-angle computation for source type A0. Those steps are documented in the [paper](../paper/manuscript.pdf), the [exact replay](../verification/) and the [original formalization assessment](FORMALIZATION_FEASIBILITY.md). The original [Aristotle request](aristotle/) was prepared for the wider target. The graph certificate was written separately.
