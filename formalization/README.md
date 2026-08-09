# Formalization status

State: `FORMALIZATION_NOT_ATTEMPTED`.

No theorem in this repository is kernel checked. There is no Lean badge and
no Aristotle badge.

The headline counterexample is a good formalization candidate because it is a
finite exact certificate. A practical formalization should target the finite
certificate kernel rather than attempt to formalize the entire theory of
polyhedral geodesics at once. See
[`FORMALIZATION_FEASIBILITY.md`](FORMALIZATION_FEASIBILITY.md).

The Aristotle request packet is prepared in [`aristotle/`](aristotle/). A
returned archive is acceptable only after it is downloaded, inspected,
rebuilt with pinned dependencies, checked for placeholders/unsafe axioms, and
compared statement-for-statement with the manuscript theorem.

