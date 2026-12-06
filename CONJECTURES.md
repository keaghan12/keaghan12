# Hunting counterexamples to niche chess conjectures

## Headline results (5 Dec 2026)

| | Statement | Status | Where |
|---|---|---|---|
| A | **Odd independence density of the grid Z^d is exactly (2d-1)/(4d) for every d >= 2.** Conjecture 28 of arXiv:2510.01897 (limit 1/3) is false, the limit being 1/2 - that refutation was already published by others on 2 Dec 2026; the exact values are new. Closes their open interval 3/8 <= rho_od(Z^2) <= 5/13 at 3/8, and answers their Problem 29 in every dimension. | Hand proof + explicit construction, brute-force and LP cross-checks. The d = 2 upper bound was already formalised elsewhere (Oct 2026); the exact value for d >= 3, the construction and the general proof were not found anywhere. | `odd_grid_highdim/README.md` |
| A' | **Same proof for every abelian Cayley graph of even degree r: rho_od <= 1/2 - 1/(2r).** Knight graph: alpha_od = (7/16) n^2 + O(n), closing the paper's 7/16 - 7/15 gap (Prop. 24 / Problem 32). Hypercube Q_d, d even (Problem 40 of arXiv:2509.20763): alpha_od <= (1 - 1/d) 2^(d-1), with equality when d is a power of two, and alpha_od/2^d -> 1/2. | Hand proof; exact-solver stress test on ~60 random Cayley graphs; small hypercubes reproduce the paper's values 6, 24, 112. | `cayley_bound/README.md` |
| B | **OEIS A362016: r = 9/13 exactly.** The entry says 2/3 <= r < 8/11 and "it appears that r = 2/3". The good cells always form a 5-dependent set of kings and conversely, so r = tau_5 = 9/13. | Refutes the stated guess and gives the exact value. Exact certificate for the upper bound, explicit 13-periodic pattern for the lower bound. | `king_marking/exact_9_13.py`, `density_lp/cert_marking_4x4.json` |
| C | **Kings, each attacking at most k others: tau_5 = 9/13 and tau_4 = 3/5** (conjectured by Ionascu-Pritikin-Wright 2008, OEIS A101201; their bounds were 0.693943 and 0.608956). | tau_5 <= 9/13: exact certificate, independently checked. tau_4 <= 3/5: LP value 0.600000 on a 4 x 5 window, exact certificate not produced here. **Not new:** a Lean 4 formalisation of both (github joelcanary/lattice-density-lean, registered 26 Nov 2026) uses the same window method; this is an independent reproduction. | `density_lp/` |
| D | OEIS A348484 formula | Proved (short argument, section 2 below) | - |

Method for A-C (`density_lp/`): a translation-invariant "window" linear program.  Its dual is
a pair of potentials F, G on sub-windows with  score(P) + F(left) - F(right) + G(top) - G(bottom) <= bound
for every legal window P; summing over all window positions telescopes.  `check.py` verifies
such a certificate in exact integer arithmetic and shares no code with the LP side.

Working notes.  Candidates were mined from the OEIS (via the `oeis/oeisdata` GitHub
mirror: every entry whose name/comment mentions a chess piece or board together with
"conjecture", "empirical", "it appears", ...) and from recent arXiv abstracts.
Each sub-directory holds a self-contained search program with an independent verifier.

## Results so far

| # | Conjecture / claim | Source | Outcome | Code |
|---|---|---|---|---|
| 1 | Max density of unmarked cells with >= 3 marked king-neighbours: "it appears that r = 2/3" | OEIS A362016 (T. Rigaux, 2023) | **Refuted; exact value r = 9/13** (see headline B and below) | `king_marking/` |
| 2 | Max squares with no two exactly two steps apart (rook-wise): n^2/2, (n^2+1)/2, n^2/2+2 by n mod 4 | OEIS A348484 | **Proved true** (short argument below) | - |
| 3 | Largest "aggressor" army: a(n) - A250000(n) <= 2 for all n | OEIS A308632 (Kamenetsky 2019) | No counterexample for n = 12..20 (annealing reaches +2 only at n = 15) | `peaceable/` |
| 4 | Rooks that can all escape: equality in a(3k) >= 2k(3k+1), a(3k+1) >= 6k^2+6k+1, a(3k+2) >= (2k+1)(3k+4) | OEIS A335445 (Howroyd, Nov 2026) | model reproduces n <= 12; searches for n >= 17 see below | `rook_escape/` |
| 5 | Longest induced cycle in the n x n king graph: (n^2-5)/2 for n = 1 mod 4, n^2/2 - 3 for n = 2 mod 4 | OEIS A357501 / Beluhov 2023 | model reproduces n <= 10; at n = 18 no 90-degree-symmetric cycle of length >= 160 exists (proved infeasible); general and 180-degree searches timed out, so still open | `king_snake/` |
| 6 | Longest black-square path, even n: (n^2-n+2)/2 | OEIS A075855 (2002) | holds for n = 10 (47 proved infeasible) | `black_path/` |
| 7 | Spiral queen game recurrences a(n+4) = a(n) + 8n + 34 (resp. 38) | OEIS A395348/A395349 (Zaman, Nov 2026) | holds for the first 1500 terms | `spiral_queens/` |
| 8 | Min distinct distances of n^2 non-attacking rooks: a(n^2) = A047800(n-1) - 1 | OEIS A319476 (Kagey 2018) | every square-lattice construction for n^2 <= 196 is no better than the conjecture | `rook_distances/` |
| 9 | Toroidal kings, each attacking <= 4 others: a(n) ~ 3n^2/5 (proven ceiling 0.608956 n^2) | OEIS A101201 (Ionascu 2008) | **True** (headline C): LP upper bound 3/5; exact optimum is 3/5 (or less) for every horizontal period q <= 11 | `kings_half/` |
| 10 | Knight graph odd independence: (7/16)n^2 <= alpha_od <= (7/15)n^2 | arXiv:2510.01897 (via search snippets only) | 8x8 torus optimum is exactly 7/16; other small periods are far worse; no improvement found (open) | `knight_odd_independence/` |

### Exact densities by period (`cylinder/cyl.cpp`)

`cylinder/cyl.cpp` computes, for a fixed horizontal period q and *any* vertical period, the
exact optimal density of a doubly periodic pattern (maximum cycle mean of the row-transfer
graph, with certified matching lower and upper bounds).

| q | A362016 (cells with >= 3 marked king-neighbours) | A101201 (kings, each attacking <= 4) | A181018 (no three 1's in a line) |
|---|---|---|---|
| 3 | 2/3 | 5/9 | 4/9 |
| 4 | 2/3 | - | 1/2 |
| 5 | 17/25 | 3/5 | 12/25 |
| 6 | 2/3 | 3/5 | 1/2 |
| 7 | 52/77 | 25/42 | 10/21 |
| 8 | **11/16** | 3/5 | 1/2 |
| 9 | 92/135 | 16/27 | 38/81 |
| 10 | 41/60 | 3/5 | - |
| 11 | **53/77 = 0.68831** | 3/5 | - |

So for A362016 the best pattern with period <= 11 has density 53/77 (the true optimum 9/13 needs period 13);
for A101201 the conjectured 3/5 is exactly optimal for every horizontal period up to 11
(no counterexample); for A181018 no period up to 9 beats density 1/2.
The square-grid odd-independence ratio (arXiv:2510.01897, 3/8 <= ratio <= 5/13) was also
checked: no horizontal period up to 9 exceeds 3/8 (certified upper bounds).

### 1. A362016 - refuted, r = 9/13

**Exact value.**  Let G be the set of good cells (unmarked, at least 3 marked neighbours).
Each cell of G has at least 3 neighbours outside G, hence at most 5 inside: G is a set of
kings each attacking at most 5 others.  Conversely, if every king of a set attacks at most
5 others, marking all other cells makes every king's cell good.  So r = tau_5 = 9/13
(`king_marking/exact_9_13.py` prints the 13 x 13 pattern; `density_lp/check.py
cert_marking_4x4.json` verifies r <= 9/13 directly).  The patterns below are how the
conjecture was first refuted, before the exact value was found.

`a(n)` = maximal number of unmarked cells having at least 3 marked neighbours in the
n x n king graph.  The entry states that `r = limsup a(n)/n^2` lies in `[2/3, 8/11)` and
that "it appears from the computed terms that r = 2/3".

The following marking of the 8 x 8 **torus** has 44 good cells out of 64 (and CP-SAT
proves 44 is optimal for that torus):

```
X....X..
X..X....
.X.X.XX.
.......X
.XX.X...
....X.XX
.X......
..XX.X.X
```

Tiling the plane with it gives `a(n) >= (11/16) n^2 - O(n)`, hence
`r >= 11/16 = 0.6875 > 2/3`.  Even the simpler 5 x 5 torus pattern
`X.X.X / ..... / X.XX. / X.... / ..X..` (17/25 = 0.68) already beats 2n^2/3 on an actual
board: plainly tiled over 49 x 49 it has 1601 good cells > 2*49^2/3 = 1600.67.
A slightly denser pattern exists with horizontal period 11: the 7 x 11 block

```
X..X.....X.
X....XX.X..
..XX....X..
X....X....X
..X..X.XX..
..X.X.....X
.X....X.X.X
```

repeated downwards with each successive block shifted 5 columns to the right (a twisted
torus; it unrolls to an ordinary 77 x 11 torus) has 583 good cells out of 847, i.e. density
53/77 = 0.68831 (`king_marking/twisted.py 7 11 53`, recounted independently).  The exact
solver certifies 53/77 as the optimum for horizontal period 11, so `r >= 53/77`.

`king_marking/finite.py exact 9` reproduces the OEIS terms a(1..9), so the model is the
intended one.

### 2. A348484 - true

Squares (r,c) and (r',c') conflict iff they differ by exactly 2 in one coordinate and 0 in
the other.  So the conflict graph splits into four grid graphs according to
(r mod 2, c mod 2), of sizes ceil(n/2) or floor(n/2) on each side, and a maximum
independent set of an a x b grid graph has ceil(ab/2) vertices.  Summing the four
pieces gives n^2/2 (n = 0 mod 4), n^2/2 + 2 (n = 2 mod 4) and (n^2+1)/2 (n odd).

## Newer results (December 2026)

| | Problem | Result | Kind | Where |
|---|---|---|---|---|
| E | Problem 31 of arXiv:2510.01897: bishop graph on a p x q board (2 <= p <= q) | alpha_od = 2*floor((q-1)/(p+1)) + 2 and chi_so = ceil(p*min(q,p+1)/2) | elementary proof + computer check | `bishop_pq/` |
| F | r-Rook / r-Bishop odd density (Theorems 19, 21 there: between 1/(2r+1) and 3/(4r+3)) | r = 2: exactly 1/5 (lower bound is sharp); r = 3: exactly 1/5 (upper bound is sharp); r >= 4 open | exact LP certificate (r=2), explicit lattice (r=3) | `rook_odd/` |
| G | Section 3.1 of arXiv:2510.01897: chi_so of grids P_n x P_m (4 or 5?) | exact rule (4 iff (k-1) divides l with k even or l/(k-1) even, for some ordering); proved for min(n, m) <= 16 and all sizes of the other side; confirms the authors' belief f(k,k) = 5 for even k <= 16; conjectured in general | computer proof (automaton) | `grid_so/` |
| H | Problem 32 there: knight graph, chi_so | infinite board: exactly 4; boards containing 10x10 need >= 4; finite boards irregular | SAT with checked DRUP proof + explicit 4 x 8 pattern | `knight_so/` |
| I | Problem 32 there: knight graph, alpha_od on p x q boards, p <= 5 | exact for all q (eventually periodic increments; densities 1/3, 4/19, 13/42, 7/20) | computer proof (max-plus recursion) | `knight_thin/` |
