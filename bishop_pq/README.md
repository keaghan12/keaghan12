# The bishop graph on a p x q board (Problem 31 of arXiv:2510.01897)

Caro, Petruševski, Škrekovski and Tuza show that the bishop graph on an n x n board has
odd independence number 2 and strong odd chromatic number ⌈n²/2⌉, and ask (Problem 31)
for both numbers on a p x q board.

**Theorem.** Let 2 ≤ p ≤ q. For the bishop graph B on the p x q board,

    α_od(B) = 2⌊(q−1)/(p+1)⌋ + 2,        χ_so(B) = ⌈p·min(q, p+1)/2⌉.

(For p = 1 there are no edges: α_od = q, χ_so = 1.)  For q = p this is their Proposition 20.

## Proof

Rows are 1..p, columns 1..q. B has two components (the two cell colours).

*Step 0 (from the paper).* The neighbourhood of a cell is the union of two cliques (its two
diagonals), so B is claw-free. In a claw-free graph a set is odd independent iff its
members are pairwise at distance ≥ 3. So α_od = α(B²) and χ_so = χ(B²).

*Step 1 (distance lemma).* Take two cells x = (a,b), x' = (a',b') of the same colour, with
d = b'−b ≥ 0 and e = a'−a. The two diagonals through x meet the two through x' in the points

    P1 = ((a+a'+d)/2, (b+b'+e)/2),     P2 = ((a+a'−d)/2, (b+b'−e)/2)

(integers, since d ≡ e mod 2); dist(x,x') ≤ 2 iff x, x' share a diagonal or P1 or P2 is on the board.

* If |e| > d: then |e| ≤ p−1 ≤ q−1, both points have rows between a and a', and their
  columns add up to b+b' and differ by |e| ≤ q−1, so at least one lies in 1..q. Distance ≤ 2.
* If |e| ≤ d: both points have columns between b and b'. Both rows are off the board
  iff (a+a'+d)/2 ≥ p+1 and (a+a'−d)/2 ≤ 0 (they cannot be off on the same side because
  the rows add up to a+a' ∈ [2, 2p]). That is, iff  **2p+2−d ≤ a+a' ≤ d**.

So: dist(x,x') ≥ 3  iff  |e| < d and 2p+2−d ≤ a+a' ≤ d.  In particular this forces d ≥ p+1,
and for d = p+1 it forces a+a' = p+1; for d ≥ 2p+2 it always holds.

*Step 2 (α_od).* Upper bound: in one component, the members of a distance-≥3 set have
columns pairwise differing by at least p+1, so there are at most ⌊(q−1)/(p+1)⌋+1 of them.
Lower bound: take the cells in columns 1, p+2, 2p+3, ... with rows alternating a, p+1−a, a, ...
They all have the same colour; neighbours in the list have d = p+1 and a+a' = p+1; cells
with the same row have d ≥ 2p+2. Use a = 1 for one colour and a = 2 for the other.

*Step 3 (χ_so).* Lower bound: by Step 1 all cells of one colour inside p+1 consecutive
columns (or the whole board if q = p) are pairwise at distance ≤ 2, and the larger colour
class there has ⌈p·min(q,p+1)/2⌉ cells. Upper bound for q ≥ p+1: give cell (a,b) the label
(a*, (b−1) mod (p+1)) where a* = a if ⌊(b−1)/(p+1)⌋ is even and p+1−a otherwise. Two cells
with the same label have the same colour, d = k(p+1), and either k odd and a+a' = p+1,
or k even and a = a'; in every case Step 1 gives distance ≥ 3. Each colour uses p(p+1)/2
labels and the two components can share them. ∎

## Checks

* `table.py` — α_od straight from the definition (no use of claw-freeness), p ≤ 7, q ≤ 20.
* `verify.py` — α(B²) for 2 ≤ p ≤ 10, p ≤ q ≤ 34 (0 mismatches) and χ(B²) for p ≤ 6, q ≤ 16
  (upper and lower bound both confirmed by CP-SAT). Output in `verify.log`.

## Status

Human-checkable elementary proof plus computer confirmation; not refereed, not in Lean.
Searches (arXiv, the Queen-graph follow-up 2608.19024, the omega-institute repository)
found no earlier solution of Problem 31; that is absence of evidence, not a guarantee.
