# Odd independence density of the grid Z^d is exactly 1/2 - 1/(4d)   (d >= 2)

Source of the problems: Caro, Petrusevski, Skrekovski, Tuza, *The odd independence number of
graphs, II: finite and infinite grids and chessboard graphs*, arXiv:2510.01897.

An *odd independent set* S is an independent set such that every vertex outside S has either
no neighbour or an odd number of neighbours in S.  rho_od(G) is the largest density.

* The paper proves 3/8 <= rho_od(Z^2) <= 5/13 and rho_od(Z^d) >= 1/3.
* **Conjecture 28**: lim_{d -> oo} rho_od(Z^d) = 1/3.
* **Problem 29**: must (3/8 + o(1)) n^2 independent vertices of the n x n grid contain all
  four neighbours of some vertex?

## Theorem

For every d >= 2,  **rho_od(Z^d) = (2d-1)/(4d) = 1/2 - 1/(4d)**.

Hence rho_od(Z^2) = 3/8, rho_od(Z^3) = 5/12, rho_od(Z^4) = 7/16, ... and the limit is 1/2:
Conjecture 28 is false.  The upper bound needs much less than oddness:

> (*) If S is an independent set in Z^d (d >= 2) and no vertex has all its 2d neighbours
> in S, then S has upper density at most (2d-1)/(4d).

For d = 2 this is a positive answer to Problem 29.  (For d = 1 the formula fails: the
answer is 1/3.)

### Lower bound (construction, `construct.py`)

    B = { x : (1 x_1 + 3 x_2 + 5 x_3 + ... + (2d-1) x_d) mod 4d  is 0 or 1 }
    S = { x : x_1 + ... + x_d even, x not in B }

Moving to a neighbour changes the weighted sum by one of +-1, +-3, ..., +-(2d-1); these are
all the odd residues mod 4d, each exactly once.  From an even residue exactly one of them
leads to 1 and none to 0; from an odd residue exactly one leads to 0 and none to 1.
So every vertex has exactly one neighbour in B.

S consists of even points, so it is independent.  A vertex outside S is either odd - then
its 2d neighbours are even and exactly one of them is in B, so it has 2d-1 neighbours in S -
or it is an even point of B, and then it has no neighbour in S.  So S is odd independent.
B has density 2/(4d), equally split between even and odd points, so S has density
1/2 - 1/(4d).  `construct.py` re-checks all this by brute force on the torus (Z_{4d})^d
for d = 1..5.

### Upper bound (proof of (*))

Work in a box Q = [1,n]^d; everything below is exact up to O(n^{d-1}) boundary terms, which
do not affect densities.  Call a vertex outside S a *j-vertex* if it has exactly j neighbours
in S, and let N_j be the number of j-vertices in Q; by hypothesis 0 <= j <= 2d-1.

**Step 1 (tails).**  Let v be a (2d-1)-vertex and u its unique neighbour not in S; write
u = v - e, where e is plus or minus a unit vector.  For each of the other 2d-2 directions f,
the vertex u + f is adjacent to v + f, which is in S; so u + f is not in S.  Also v is not
in S.  Hence the only neighbour of u that can be in S is u - e:  **u is a 0-vertex or a
1-vertex.**

**Step 2 (multiplicity).**  A 0-vertex is the tail of at most 2d vertices.  A 1-vertex u is
the tail of at most one: let w = u - e be its neighbour in S and suppose u is the tail of
v = u + f.  Then f != -e (as w is in S and v is not).  If f != e, then v - e = u + f - e is
a neighbour of v other than u, so it is in S; but it is adjacent to w = u - e, which is in S,
contradicting independence.  So f = e, and v = u + e is determined by u.  Therefore

    N_{2d-1} <= 2d N_0 + N_1.                                             (1)

**Step 3 (counting).**  Counting edges between S and its complement,
2d |S| = sum_j j N_j, and |Q| = |S| + sum_j N_j.  The claim |S| <= (2d-1)/(4d) |Q| is
equivalent to (2d+1)|S| <= (2d-1) sum_j N_j, i.e. to

    (2d-1)/(2d) N_{2d-1}  <=  sum_{j <= 2d-2} c_j N_j,   c_j = (2d-1) - (2d+1) j/(2d).   (2)

Here c_j >= c_{2d-2} = 1/d > 0 for all j <= 2d-2, c_0 = 2d-1, and
c_1 = (4d^2-4d-1)/(2d) >= (2d-1)/(2d) exactly when d >= 2.  By (1),

    (2d-1)/(2d) N_{2d-1} <= (2d-1) N_0 + (2d-1)/(2d) N_1 <= c_0 N_0 + c_1 N_1,

which gives (2).  QED

### Machine cross-checks

* d = 2: `density_lp/cert_grid_odd_3x3.json` and `cert_grid_p29_3x3.json` are exact
  3 x 3 window certificates for 3/8 (checked by `density_lp/check.py`, 62 fillings).
* d = 3: `density_lp/grid3d.py 3 3 3` (a linear program over 3 x 3 x 3 windows) returns
  0.416667 = 5/12.

### Prior work (full search, 5 Dec 2026)

* d = 2 upper bound (Problem 29): proved and Lean-formalised in the-omega-institute/trureturing
  (issue #13750, PR #14271, 7 Oct 2026).  **Not new.**
* Conjecture 28 was already refuted there (issue #38163, PR #38186, merged 2 Dec 2026):
  1/2 - 1/(2q) <= rho_od(Z^d) <= (2d-1)/(4d-1), q = largest power of two <= 2d, so the limit
  is 1/2.  **The refutation itself is not new**; that file says the exact finite-dimensional
  values "remain outside this settlement".
* Not found anywhere: the upper bound (2d-1)/(4d), hence the exact value for every d >= 2
  (e.g. rho_od(Z^3) = 5/12; previously 3/8 <= . <= 5/11), and the construction above reaching
  it in every dimension (theirs reaches it only when d is a power of two).
