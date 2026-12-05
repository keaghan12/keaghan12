# Hunting counterexamples to niche chess conjectures

Working notes.  Candidates were mined from the OEIS (via the `oeis/oeisdata` GitHub
mirror: every entry whose name/comment mentions a chess piece or board together with
"conjecture", "empirical", "it appears", ...) and from recent arXiv abstracts.
Each sub-directory holds a self-contained search program with an independent verifier.

## Results so far

| # | Conjecture / claim | Source | Outcome | Code |
|---|---|---|---|---|
| 1 | Max density of unmarked cells with >= 3 marked king-neighbours: "it appears that r = 2/3" | OEIS A362016 (T. Rigaux, 2023) | **Refuted.** see below | `king_marking/` |
| 2 | Max squares with no two exactly two steps apart (rook-wise): n^2/2, (n^2+1)/2, n^2/2+2 by n mod 4 | OEIS A348484 | **Proved true** (short argument below) | - |
| 3 | Largest "aggressor" army: a(n) - A250000(n) <= 2 for all n | OEIS A308632 (Kamenetsky 2019) | No counterexample for n = 12..20 (annealing reaches +2 only at n = 15) | `peaceable/` |
| 4 | Rooks that can all escape: equality in a(3k) >= 2k(3k+1), a(3k+1) >= 6k^2+6k+1, a(3k+2) >= (2k+1)(3k+4) | OEIS A335445 (Howroyd, Nov 2026) | model reproduces n <= 12; searches for n >= 17 see below | `rook_escape/` |
| 5 | Longest induced cycle in the n x n king graph: (n^2-5)/2 for n = 1 mod 4, n^2/2 - 3 for n = 2 mod 4 | OEIS A357501 / Beluhov 2023 | model reproduces n <= 10; CP-SAT too slow at n = 18, open | `king_snake/` |
| 6 | Longest black-square path, even n: (n^2-n+2)/2 | OEIS A075855 (2002) | holds for n = 10 (47 proved infeasible) | `black_path/` |
| 7 | Spiral queen game recurrences a(n+4) = a(n) + 8n + 34 (resp. 38) | OEIS A395348/A395349 (Zaman, Nov 2026) | holds for the first 1500 terms | `spiral_queens/` |
| 8 | Min distinct distances of n^2 non-attacking rooks: a(n^2) = A047800(n-1) - 1 | OEIS A319476 (Kagey 2018) | every square-lattice construction for n^2 <= 196 is no better than the conjecture | `rook_distances/` |
| 9 | Toroidal kings, each attacking <= 4 others: a(n) ~ 3n^2/5 (proven ceiling 0.608956 n^2) | OEIS A101201 (Ionascu 2008) | model reproduces a(3..10); no torus up to 7x10 exceeds 3/5; targeted searches on larger periods in progress | `kings_half/` |
| 10 | Knight graph odd independence: (7/16)n^2 <= alpha_od <= (7/15)n^2 | arXiv:2510.01897 (via search snippets only) | 8x8 torus optimum is exactly 7/16; other small periods are far worse; no improvement found | `knight_odd_independence/` |

Further torus optima for item 1 (CP-SAT): 9x9 -> 55/81 (optimal), 10x10 >= 67, 11x11 >= 82,
12x12 >= 97; none beats 11/16, so the best lower bound found is r >= 11/16.

### 1. A362016 - refuted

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
`king_marking/finite.py exact 9` reproduces the OEIS terms a(1..9), so the model is the
intended one.

### 2. A348484 - true

Squares (r,c) and (r',c') conflict iff they differ by exactly 2 in one coordinate and 0 in
the other.  So the conflict graph splits into four grid graphs according to
(r mod 2, c mod 2), of sizes ceil(n/2) or floor(n/2) on each side, and a maximum
independent set of an a x b grid graph has ceil(ab/2) vertices.  Summing the four
pieces gives n^2/2 (n = 0 mod 4), n^2/2 + 2 (n = 2 mod 4) and (n^2+1)/2 (n odd).
