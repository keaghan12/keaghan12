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
  clauses, UNSAT). A 9 x 11 patch is also impossible; 9 x 10 and 9 x 9 are possible.
  No human-readable proof is known to us.

**Corollary 2.** Every finite knight board that contains a 10 x 10 (or 9 x 11) sub-board has
chi_so >= 4, since the conditions used in the patch are a subset of the board's conditions.

**Finite boards are irregular (data only).** Exact values for small boards (`chi.py table`):
chi_so = 4 for 4x8, 4x9, 5x10, 6x8, 7x10, 14x14, 14x20, 22x22; but 9x9, ..., 13x13, 15x15,
16x16, 14x18, 14x22 have no 4-colouring, and 10x10 and 11x11 have no 5-colouring. Corners
and edges are not the obstruction by themselves (`corner.py`: corner and edge patches up to
12 x 12 are 4-colourable). We do not have a conjecture for the finite case.

## Status

Computer-assisted (the lower bound is an exhaustive search, not a written proof); reviewed
by an independent AI referee with its own code; not refereed by a human; not in Lean.
No earlier determination was found (search of December 2026).
