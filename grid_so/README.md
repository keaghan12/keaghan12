# Strong odd chromatic number of rectangular grids P_n x P_m (Section 3.1 of arXiv:2510.01897)

Write f(n, m) = chi_so(P_n x P_m). Theorem 15 of the paper proves f <= 5 always, f >= 4 for
n, m >= 4, f(n, m) <= 4 when one side k is even and k - 1 divides the other side, and
f(k, k) = 5 for odd k; it states the belief that f(k, k) = 5 for all even k >= 4 "however,
we are unable to provide a succinct argument for this". So for n, m >= 4 the value is 4 or 5
and the question is which.

## Result

**Rule.** Call (n, m) *good* if, for (k, l) = (n, m) or (m, n):
k - 1 divides l, and (k is even or l/(k-1) is even).

**Theorem (computer-assisted).** Let 2 <= n <= 16 and m >= 2 be arbitrary. Then

    f(n, m) = 3  if {n, m} = {3, 4},
    f(n, m) = 4  if (n, m) is good and {n, m} != {3, 4},
    f(n, m) = 5  otherwise.

**Conjecture.** The same holds for all n, m >= 2.

Consequences (all within the proved range):

* f(k, k) = 5 for every k with 3 <= k <= 16, even or odd: the authors' belief is confirmed
  for even k <= 16.
* The paper's sufficient condition (iv) is not the whole story: there is a second family,
  **n odd and m an even multiple of n - 1** (value 4, except 3 x 4 where it is 3), e.g.
  f(3, 8) = f(5, 8) = f(5, 16) = f(7, 12) = f(9, 16) = f(11, 20) = f(13, 24) = 4; none of these
  is covered by (iv). For odd n >= 5 a single n x (n-1) block is not 4-colourable, but
  n x 2(n-1) has a colouring whose right half is the mirror image of the left half with the
  colours swapped in pairs (checked for n = 3, 5, 7, 9, 11).
* f(2, m) = 4 for all m >= 2. f(3, m) = 4 exactly when m = 2 or (4 divides m and m >= 8);
  f(3, 4) = 3; otherwise f(3, m) = 5.
* Three colours suffice only for {3, 4} (and for paths); so f(n, m) >= 4 for all n, m >= 2
  other than {3, 4}, which extends part (iii) of Theorem 15 to n in {2, 3}. (For n, m >= 4
  this is the paper's (iii); for n = 2, 3 it is `automaton.py three 2 3`, logged in
  `automaton3.log`: no state is reachable for m >= 2 when n = 2 and for m >= 5 when n = 3.)

## How it is proved (`automaton.py`)

Fix n. Build the grid column by column. A state is the pair (previous column, current
column); appending a column checks the conditions of all cells of the current column. Colours
are renamed in order of first appearance (the conditions are symmetric in the colours), so
there are finitely many states. Let R_m be the set of states reachable after m columns; then
R_{m+1} = F(R_m) for a fixed map F, and P_n x P_m is colourable iff some state of R_m passes
the check of its last column with no column to the right. As soon as R_{m0+c} = R_{m0}, the
sequence R_m is periodic from m0 on, hence so is the answer: finitely many values decide all m.
The program finds m0 and c for each n (c = n - 1 for even n and 2(n - 1) for odd n), prints the
colourable m, and compares them, including the periodic continuation, with the rule.
Why a finite comparison suffices: for m >= n + 2 the rule is periodic in m with period
2(n - 1), every period c found divides 2(n - 1), and the comparison window consists of at
least 2(n - 1) consecutive values of m >= m0 + c.
Output: `automaton.log`.

Independent cross-check: `grid4.py N` decides every n, m <= N by SAT (CaDiCaL) straight from
the definition; for N = 20 it agrees with the rule in all 190 cases
(and the referee's own SAT encoding agrees for all n, m <= 24, 276 cases, plus a sample of
long thin grids and a few cases with n >= 17, which also follow the conjecture).

## What is not proved

The conjecture for n, m >= 17, i.e. a proof for all sizes at once. `billiard.py` records one
natural necessary condition (a parity count along billiard paths, generalising the paper's
diagonal argument for odd squares); it is far from sufficient.

## Status

Computer proof for n <= 16 and all m; reviewed by an independent AI referee with its own
code; not refereed by a human; not in Lean. No earlier determination was found (search of
December 2026).
