# Partial Lean formalization

`AffineRace.lean` proves the integer affine comparison underlying the smallest-slope tie rule, the fact that tied lines of equal slope coincide, and the integer square conservation identity under either sign. The manuscript establishes interval-wise stability with finitely many real-valued lines, the conditional Gaussian law, càdlàg paths and independence from the future increments.

From this directory run `lake build` with Lean 4.30.0. The three checked statements and their axioms are recorded in [the local receipt](../receipts/lean-axioms.txt).
