# Odd independence in r-Rook (and r-Bishop) graphs

The r-Rook graph joins two squares of the infinite board when a rook can move between them
in one move of length at most r.  arXiv:2510.01897, Theorem 19:

    1/(2r+1) <= rho_od(r-Rook) <= 3/(4r+3).

Each component of the infinite r-Bishop graph is isomorphic to the r-Rook graph, so the same
values are expected for bishops (as in the paper's Theorem 21); the passage between the two
density normalisations (squares vs. 45-degree-rotated squares, two components) is routine
because both bounds hold with an O(perimeter) error on any region, but it is not written out here.

| r | paper's interval | result here | how |
|---|---|---|---|
| 1 | [1/3, 3/7] | 3/8 (the square grid; see `odd_grid_highdim/`) | proof |
| 2 | [1/5, 3/11] | **1/5 exactly** - the paper's lower bound is the truth | exact window certificate `cert_rook2_5x5.json`, checked by `density_lp/check.py` (5328 legal 5 x 5 windows) |
| 3 | [1/7, 1/5] | **1/5 exactly** - the paper's upper bound is the truth | `verify_r3.py`: S = {x + 2y = 0 mod 5}; every outside cell is attacked exactly 3 times |

So neither bound of Theorem 19 is the right formula: the lower one is sharp at r = 2 and
the upper one at r = 3, and the density does not decrease from r = 2 to r = 3.

Files: `torus.py` (exact optimum on small tori), `lp.py` (window LP upper bound),
`lattice.py` (best lattice patterns: for r <= 16 only r = 3 reaches the upper bound, and for
r >= 4 lattices are worse than the paper's construction), `local_min.py` (shows that the
naive "every rook has at least r singly attacked cells on its cross" discharging rule is
false, so a hand proof for r = 2 needs something subtler).

Open: the value for r >= 4.

## r >= 4 (inconclusive)

`quotient.py` searches unions of cosets of every period lattice of index <= 48
(logs `quot_r4.log`, `quot_r5.log`, `quot_r6.log`). Nothing beats the paper's lower
bound 1/(2r+1): r = 4 reaches 1/9; for r = 5, 6 the search range is too small even to
reach the paper's own construction. So for r >= 4 the gap [1/(2r+1), 3/(4r+3)] stays open.

## Note on the upper bound 3/(4r+3) for the infinite graph

The paper's Proposition 3 is stated for finite graphs. For the infinite r-Rook graph the same
count works directly: a cell outside S has an odd number <= 4 of neighbours in S (the graph is
K_{1,5}-free), hence <= 3; each
cell of S at distance >= r from the boundary of an n x n box B has all its 4r neighbours in
B \ S. So 4r(|S ∩ B| - O(rn)) <= 3(n^2 - |S ∩ B|), i.e. |S ∩ B| <= 3n^2/(4r+3) + O(n) for
every box.

## Review

An independent AI referee (own code: literal-definition check of the r = 3 lattice, its own
enumeration of the 5328 legal 5x5 windows and re-verification of the certificate with exact
fractions, and an exact search over all period lattices of index <= 64 for r = 2) found both
results correct. Not refereed by a human; not in Lean.
