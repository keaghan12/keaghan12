# Odd independence number of the knight graph on thin boards (part of Problem 32 of arXiv:2510.01897)

Problem 32 asks for alpha_od of the knight graph on the p x q board. For fixed small p the
answer for **all** q follows from a finite computation (`dp.py`).

| p | alpha_od(p x q) | limit of alpha_od / (pq) |
|---|---|---|
| 1 | q (no edges) | 1 |
| 2 | 4*floor((q+4)/6), plus 2 if q = 1 mod 6 | 1/3 |
| 3 | alpha(q+19) = alpha(q) + 12 for q >= 45 | 4/19 |
| 4 | alpha(q+84) = alpha(q) + 104 for q >= 59 (the values suggest period 21, increment 26) | 13/42 |
| 5 | alpha(q+8) = alpha(q) + 14 for q >= 49 | 7/20 |

The first values (q = 1, 2, ...) are printed by `dp.py p Q`; e.g. p = 3: 3 4 3 4 5 6 5 7 9 9
9 10 12 11 12 14 ..., p = 4: 4 4 4 5 6 8 8 12 12 12 13 16 ..., p = 5: 5 4 5 6 11 10 11 12 15 18 19 ...
Note the non-monotone starts (3 x 2 beats 3 x 3; 5 x 5 beats 5 x 6). For comparison the
paper's bounds for large square boards are 7/16 <= density <= 7/15 (and 7/16 is the truth by
the Cayley bound in this repository).

## Why the computation is a proof

Process the board column by column; the state is the content of the last four columns.
Appending a column checks independence against the two columns before it and the odd
condition for the cells two columns back (all their neighbours are then known). Let v_q be
the vector of best sizes per state after q columns; then v_{q+1} = v_q (x) M in max-plus
algebra, with the same M for all q >= 3. `dp.py` finds q0, c, L and verifies:

* (U) v_{q0+c} <= v_{q0} + L entrywise. By monotonicity alpha(q+c) <= alpha(q) + L for all q >= q0.
* (D) Let D be the states where (U) holds with equality and x the restriction of v_{q0} to D.
  Then (x (x) M^c) >= x + L on D. So the values reachable from x grow by at least L every c steps.
* (B) For t = 0..c-1 the best completed value reachable from x (x) M^t equals alpha(q0+t).

Together: alpha(q0+t+mc) = alpha(q0+t) + mL for all m >= 0, t < c.

Cross-check: `alpha.py` computes alpha_od straight from the definition with CP-SAT; it
agrees with `dp.py` for p = 2, 3 (q <= 36), p = 4 (q <= 18), p = 5 (q <= 11).

## Status

Computer proof; reviewed by an independent AI referee with its own code; not refereed by a
human; not in Lean. No earlier determination was found (search of December 2026).
