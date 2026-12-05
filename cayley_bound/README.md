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

## Consequences (problems from arXiv:2509.20763 and arXiv:2510.01897)

| Graph | r | Known before | Now |
|---|---|---|---|
| Grid Z^d, d >= 2 | 2d | 1/3 <= rho_od; d = 2: [3/8, 5/13]; Conjecture 28: limit 1/3 | **rho_od = (2d-1)/(4d)**, limit 1/2 |
| **Knight graph** (Prop. 24, Problem 32) | 8 | (7/16) n^2 - O(n) <= alpha_od <= (7/15) n^2 | **alpha_od = (7/16) n^2 + O(n)**, infinite board density exactly 7/16 |
| Hypercube Q_d, d even (Problem 40, Cor. 27) | d | alpha_od <= (1 - 1/(2d-1)) 2^(d-1); exact only for d = 4, 6, 8; "is the limit 1/2?" | (1 - 1/q) 2^(d-1) <= **alpha_od(Q_d) <= (1 - 1/d) 2^(d-1)**, q = largest power of 2 <= d.  Equality when d is a power of 2 (6, 112, 30720, ...); limit of alpha_od/2^d is 1/2: **yes** |
| Tori C_k x C_k, knight tori, ... | 4, 8 | sup <= rho_od(Z^2) | alpha_od(C_k x C_k) <= 3k^2/8 exactly |

Hypercube lower bound (`hypercube.py`): q = 2^m, C = { y in Z_2^q : XOR of the indices
i in {0..q-1} with y_i = 1 is 0 }.  Every y has exactly one neighbour in C when y has
odd weight restricted suitably - precisely, with T = { x of even weight whose first q
coordinates lie in C }, every odd-weight vertex has an odd number (1 + (d-q)[prefix in C])
of neighbours in T, so S = (even-weight vertices) \ T is odd independent with
|S| = (1/2 - 1/(2q)) 2^d.  The script verifies the construction for the given d and, for
d <= 8, the exact optimum by CP-SAT (6, 24, 112, as in the paper).

Knight lower bound: the paper's construction, or the 8 x 8 torus pattern found by
`knight_odd_independence/torus.py` (28 of 64 cells).

Prior work: see `odd_grid_highdim/README.md`.  The hypercube lower-bound idea also appears
in the open pre-registration the-omega-institute/trureturing#38163 (2 Dec 2026), which has
the weaker upper bound (r-1)/(2r-1).  I found no source for the (r-1)/(2r) bound, the knight
density 7/16, or the exact hypercube values.
