# A general bound: abelian Cayley graphs of even degree

**Theorem.**  Let Gamma be an abelian group and X = -X a set of r >= 3 non-zero elements;
G = Cay(Gamma, X) (x ~ x + e for e in X).  If S is an independent set of G and no vertex has
all its r neighbours in S, then

    density(S) <= (r-1)/(2r) = 1/2 - 1/(2r).

(For finite Gamma: |S| <= (r-1)|Gamma|/(2r), no error term.  For Gamma = Z^d: upper density,
and |S| <= (r-1)/(2r) n^d + O(n^{d-1}) inside a box of side n.)

When r is even, an odd independent set never contains a full neighbourhood (r is even and
not 0), so **rho_od(G) <= 1/2 - 1/(2r) for every abelian Cayley graph of even degree r >= 4**.

*Proof.*  Identical to `odd_grid_highdim/README.md` with 2d replaced by r; only
translation-invariance of adjacency is used.  A vertex outside S with j neighbours in S is a
j-vertex.  (1) If v is an (r-1)-vertex and u = v - e its neighbour outside S, then for every
f in X other than +-e the vertex u + f is adjacent to v + f, which is in S; and u + e = v is
not in S; so u is a 0- or 1-vertex.  (2) A 1-vertex u with S-neighbour u - e is the tail only
of v = u + e: if u were the tail of v = u + f with f != e, then v - e = u + f - e would be in S
and adjacent to u - e, also in S.  So N_{r-1} <= r N_0 + N_1.  (3) With r|S| = sum j N_j the
claim is equivalent to (r-1)/r N_{r-1} <= sum_{j<=r-2} c_j N_j, c_j = (r-1) - (r+1)j/r,
where all c_j > 0, c_0 = r-1 and c_1 >= (r-1)/r iff r >= 3.  QED

`stress.py` computes the exact maximum by CP-SAT on ~60 random Cayley graphs of Z_a x Z_b
plus knight and grid tori: never above the bound, several times equal to it.

**Independent referee pass (5 Dec 2026).**  A separate reviewer re-derived every step, found
no error, and solved 198 further abelian instances exactly (0 violations, 29 tight).  Points
it raised, now reflected in `note/note.tex`:
* for a box [1,n]^m in Z^m, embed it in the torus of side n + 2 rho (rho = largest coordinate
  of a generator): this gives the exact bound |S| <= (r-1)/(2r) (n + 2 rho)^m, e.g.
  alpha_od(knight, n x n) <= (7/16)(n+4)^2 and 3(n+2)^2/8 for the grid; the lower-order term
  cannot be dropped (knight n = 5: alpha_od = 11 > 10.94);
* "abelian" (or: connection set closed under conjugation) is needed - the bound fails for the
  Petersen graph (4 > 3), the dodecahedron (8 > 6) and Cay(S_4, {(12),(13),(14)}) (9 > 8);
* tori need k >= 3 (grid) and k >= 5 (knight) so that the r generators are distinct.

## Consequences (problems from arXiv:2509.20763 and arXiv:2510.01897)

| Graph | r | Known before | Now |
|---|---|---|---|
| Grid Z^d, d >= 2 | 2d | 1/3 <= rho_od; d = 2: [3/8, 5/13]; Conjecture 28: limit 1/3 | **rho_od = (2d-1)/(4d)**, limit 1/2 |
| **Knight graph** (Prop. 24, Problem 32) | 8 | (7/16) n^2 - O(n) <= alpha_od <= (7/15) n^2 | **alpha_od = (7/16) n^2 + O(n)**, infinite board density exactly 7/16 |
| Hypercube Q_d, d even (Problem 40, Cor. 27) | d | alpha_od <= (1 - 1/(2d-1)) 2^(d-1); exact only for d = 4, 6, 8; "is the limit 1/2?" | (1 - 1/q) 2^(d-1) <= **alpha_od(Q_d) <= (1 - 1/d) 2^(d-1)**, q = largest power of 2 <= d.  Equality when d is a power of 2 (6, 112, 30720, ...); limit of alpha_od/2^d is 1/2: **yes** |
| Tori C_k x C_k, knight tori, ... | 4, 8 | sup <= rho_od(Z^2) | alpha_od(C_k x C_k) <= 3k^2/8 exactly |

Hypercube lower bound (`hypercube.py`): q = 2^m, C = { y in Z_2^q : the XOR of the indices
i in {0..q-1} with y_i = 1 is 0 }.  Flipping coordinate i changes that XOR by i, so every
vertex of Q_q has exactly one neighbour in C.  Let T = { x in Q_d of even weight whose first
q coordinates lie in C }.  An odd-weight vertex has 1 + (d-q)[its prefix is in C] neighbours
in T, an odd number, hence d minus that - again odd - neighbours in
S = (even-weight vertices) \ T; vertices of T have none.  So S is odd independent and
|S| = (1/2 - 1/(2q)) 2^d.  The script verifies the construction for the given d and, for
d <= 8, the exact optimum by CP-SAT (6, 24, 112, as in the paper).

Knight lower bound: the paper's construction, or the 8 x 8 torus pattern found by
`knight_odd_independence/torus.py` (28 of 64 cells).

Prior work (full search 5 Dec 2026, details in `odd_grid_highdim/README.md`): the hypercube
lower bound and the limit 1/2 for both grids and hypercubes are already in
the-omega-institute/trureturing (merged 2 Dec 2026), with upper bound (r-1)/(2r-1).
Not found anywhere: the (r-1)/(2r) bound, the knight density 7/16, the exact grid values
for d >= 3, the hypercube upper bound (1 - 1/d) 2^(d-1) and hence exactness for d = 2^k.
OEIS A362016 still carries only the 2023 comments; nobody has linked it to 9/13.
