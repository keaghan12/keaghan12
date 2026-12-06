# Strong odd colourings of the knight graph (part of Problem 32 of arXiv:2510.01897)

A strong odd colouring is a proper colouring in which, around every cell, each colour that
appears among the knight-neighbours appears an odd number of times; chi_so is the least
number of colours. The paper asks for chi_so of the knight graph (Problem 32) and gives no value.

## Results

**Theorem 1.** The infinite knight graph (on Z^2) has chi_so = 4.

* Upper bound: the colouring `colour(x, y) = T[x mod 4][y mod 8]` with

      0 2 0 1 3 1 3 2
      1 0 1 0 2 3 2 3
      3 2 3 2 3 2 3 2
      2 3 2 3 2 3 2 3

  is a strong odd colouring (`verify4.py`, 32 cells to check).
* Lower bound: there is no 3-colouring of a 10 x 10 patch of the board that is proper and
  satisfies the odd condition at the 36 cells whose 8 neighbours all lie in the patch.
  This is a finite computer search, done twice with different solvers and encodings:
  `patch.py 3` (CP-SAT) and `lower_sat.py 10 10` (CNF + CaDiCaL: 300 variables, 14980
  clauses, UNSAT). A 9 x 11 patch is also impossible (`lower_sat.py 9 11`); 9 x 10 and 9 x 9 are
  possible. The referee additionally produced DRUP proofs with a third solver (Glucose) and
  checked them with an independent forward RUP checker (10 x 10: 3014 lemmas; 9 x 11: 4430).
  The 10 x 10 instance and its proof are included: `patch_10x10.cnf`, `proof_10x10_glucose4.drup`.
  No human-readable proof is known to us.

**Corollary 2.** Every p x q knight board with p, q >= 10, or with min(p, q) >= 9 and
max(p, q) >= 11, has chi_so >= 4: a cell at distance >= 2 from the border of a 10 x 10
(or 9 x 11) sub-board has all 8 of its neighbours inside the sub-board, so the patch
conditions are a subset of the board's conditions.

**Finite boards are irregular (data only).**

* chi_so = 4 for 4x8, 4x9, 5x10, 6x8, 7x10, 14x14, 14x20, 22x22 (witnesses validated by the
  referee from the definition).
* No 4-colouring: 9x9, 10x10, 11x11, 12x12, 13x13, 16x16, 14x18, 14x22 (two solvers), and
  15x15 (our two solvers; the referee's run timed out).
* 9x9 has no 5-colouring and has a 6-colouring, so chi_so(9x9) = 6. 10x10 and 11x11 have no
  5-colouring according to a single CP-SAT run each (not independently confirmed).
* Corners and edges are not the obstruction by themselves (`corner.py`: corner and edge
  patches up to 12 x 12 are 4-colourable).

We do not have a conjecture for the finite case.

## Status

Computer-assisted (the lower bound is an exhaustive search, not a written proof); reviewed
by an independent AI referee with its own code; not refereed by a human; not in Lean.
No earlier determination was found (search of December 2026).
