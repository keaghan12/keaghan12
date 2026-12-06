# Odd independence number of the knight graph on thin boards (part of Problem 32 of arXiv:2510.01897)

Problem 32 asks for alpha_od of the knight graph on the p x q board. For fixed small p the
answer for **all** q follows from a finite computation (`dp.py`).

| p | alpha_od(p x q) | limit of alpha_od / (pq) |
|---|---|---|
| 1 | q (no edges) | 1 |
| 2 | 4*floor((q+4)/6), plus 2 if q = 1 mod 6 (all q >= 1) | 1/3 |
| 3 | alpha(q+19) = alpha(q) + 12 for all q >= 38 (fails at 37) | 4/19 |
| 4 | alpha(q+21) = alpha(q) + 26 for all q >= 59 (fails at 58) | 13/42 |
| 5 | alpha(q+8) = alpha(q) + 14 for all q >= 25 (fails at 24) | 7/20 |

The statement for p = 3, 4, 5 is completed by the initial values, listed in full in
`values.txt` (q <= 120).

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
algebra, with the same M for all q >= 2 (and the same completion rule for q >= 2). `dp.py` finds q0, c, L and verifies:

* (U) every state reachable after q0+c columns is reachable after q0 columns, and
  v_{q0+c} <= v_{q0} + L entrywise. The maps v -> v (x) M and "best completed value" are
  monotone and commute with adding constants, so alpha(q+c) <= alpha(q) + L for all q >= q0.
* (D) Let D be the states where (U) holds with equality and x the restriction of v_{q0} to D.
  Then (x (x) M^c) >= x + L on D. So the values reachable from x grow by at least L every c steps.
* (B) For t = 0..c-1 the best completed value reachable from x (x) M^t equals alpha(q0+t).

Together: alpha(q0+t+mc) = alpha(q0+t) + mL for all m >= 0, t < c.

Certificates found: (p; q0, c, L) = (2; 4, 6, 4), (3; 45, 19, 12), (4; 59, 84, 104), (5; 49, 8, 14).
The sharper statements in the table follow from these and the exact values: e.g. for p = 4,
alpha(q+21) - alpha(q) - 26 is 84-periodic for q >= 59 and vanishes for 59 <= q <= 142.

Cross-check: `alpha.py` computes alpha_od straight from the definition with CP-SAT; it
agrees with `dp.py` for p = 2, 3 (q <= 36), p = 4 (q <= 18), p = 5 (q <= 11). The referee's
own two formulations agree for p = 2 (q <= 40), p = 3 (q <= 82), p = 4 (q <= 41), p = 5 (q <= 34),
and its own recursion and certificate checker reproduce all four certificates.

## Status

Computer proof; reviewed by an independent AI referee with its own code; not refereed by a
human; not in Lean. No earlier determination was found (search of December 2026).
