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
  **n odd and m an even multiple of n - 1**, e.g. f(3, 8) = f(5, 8) = f(5, 16) = f(7, 12) =
  f(9, 16) = f(11, 20) = f(13, 24) = 4. (The blocks are n x (n-1) with n odd; one block alone
  is not 4-colourable, two glued together are, the second being the mirror image of the
  first with the colours swapped in pairs.)
* f(2, m) = 4 for all m >= 2; f(3, m) = 4 exactly when 4 divides m and m >= 8.
* Three colours suffice only for {3, 4} (and for paths); so f(n, m) >= 4 for all n, m >= 2
  other than {3, 4}, which extends part (iii) of Theorem 15 to n in {2, 3}.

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
Output: `automaton.log`.

Independent cross-check: `grid4.py N` decides every n, m <= N by SAT (CaDiCaL) straight from
the definition; for N = 20 it agrees with the rule in all 190 cases.

## What is not proved

The conjecture for n, m >= 17, i.e. a proof for all sizes at once. `billiard.py` records one
natural necessary condition (a parity count along billiard paths, generalising the paper's
diagonal argument for odd squares); it is far from sufficient.

## Status

Computer proof for n <= 16 and all m; reviewed by an independent AI referee with its own
code; not refereed by a human; not in Lean. No earlier determination was found (search of
December 2026).
