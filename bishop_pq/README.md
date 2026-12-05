# The bishop graph on a p x q board (Problem 31 of arXiv:2510.01897)

Caro, Petruševski, Škrekovski and Tuza show that the bishop graph on an n x n board has
odd independence number 2 and strong odd chromatic number ⌈n²/2⌉, and ask (Problem 31)
for both numbers on a p x q board.

**Theorem.** Let 2 ≤ p ≤ q. For the bishop graph B on the p x q board,

    α_od(B) = 2⌊(q−1)/(p+1)⌋ + 2,        χ_so(B) = ⌈p·min(q, p+1)/2⌉.

(For p = 1 there are no edges: α_od = q, χ_so = 1.)  For q = p this is their Proposition 20.

## Proof

Rows are 1..p, columns 1..q. Cells of different colours are never adjacent, so B splits
into the two colour classes.

*Step 0 (reduction to distances).* The neighbourhood of a cell is the union of two cliques
(its two diagonals), so B is claw-free. Then a set S is odd independent iff its members
are pairwise at distance ≥ 3:

* (⇐, any graph) If members are pairwise at distance ≥ 3, S is independent and every
  vertex has at most one neighbour in S.
* (⇒, claw-free) If x, y ∈ S are at distance 2 with common neighbour v, then v ∉ S and v
  has at least 2 neighbours in S, hence an odd number, hence at least 3; three pairwise
  non-adjacent neighbours of v would be a claw.

A colouring is strong odd iff every colour class is an odd independent set (for v inside a
class S, v has no neighbour in S by properness; for v outside, the condition is literally
"0 or odd"). Hence α_od = α(B²) and χ_so = χ(B²). (The paper states α_od = α(G²) for
claw-free graphs; the rest is the short argument above.)

*Step 1 (distance lemma).* Take two cells x = (a,b), x' = (a',b') of the same colour, with
d = b'−b ≥ 0 and e = a'−a. A common neighbour lies on one diagonal of x and one of x'.
Two diagonals of the same direction are equal or disjoint; two of opposite directions meet
only in one of the points

    P1 = ((a+a'+d)/2, (b+b'+e)/2),     P2 = ((a+a'−d)/2, (b+b'−e)/2)

(integers, since d ≡ e mod 2). So dist(x,x') ≤ 2 iff x, x' share a diagonal or P1 or P2 is
on the board. (If P1 or P2 coincides with x or x', the two cells share a diagonal anyway.)

* If |e| > d: then |e| ≤ p−1 ≤ q−1 (the only place p ≤ q is used). Both points have rows
  between a and a'. Their columns add up to b+b' ∈ [2, 2q], so they are not both ≤ 0 nor
  both ≥ q+1; they differ by |e| ≤ q−1, so they are not one ≤ 0 and the other ≥ q+1.
  Hence one of them is on the board: distance ≤ 2.
* If |e| ≤ d: both points have columns between b and b'. Their rows add up to
  a+a' ∈ [2, 2p], so they cannot be off the board on the same side; both are off iff
  (a+a'+d)/2 ≥ p+1 and (a+a'−d)/2 ≤ 0, i.e. iff  **2p+2−d ≤ a+a' ≤ d**.
  (If |e| = d the cells share a diagonal; then a+a' ≥ |e|+2 > d, so the inequality fails,
  consistently.)

So: dist(x,x') ≥ 3  iff  |e| < d and 2p+2−d ≤ a+a' ≤ d.  In particular this forces d ≥ p+1;
for d = p+1 it says exactly a+a' = p+1; for d ≥ 2p+2 it always holds.

*Step 2 (α_od).* Upper bound: in each colour class, the members of a distance-≥3 set have
columns pairwise differing by at least p+1, so there are at most ⌊(q−1)/(p+1)⌋+1 of them;
hence α_od ≤ 2(⌊(q−1)/(p+1)⌋+1). Lower bound: take the cells in columns 1, p+2, 2p+3, ...
with rows alternating a, p+1−a, a, ... Each step changes the row by ±(p+1−2a) and the column by p+1, so row + column changes
by an even number and all these cells have the same colour. Consecutive
cells have d = p+1 and a+a' = p+1; all other pairs have d ≥ 2p+2. So the cells are pairwise
at distance ≥ 3. Use a = 1 for one colour and a = 2 for the other (this needs p ≥ 2).

*Step 3 (χ_so).* Lower bound: by Step 1 all cells of one colour inside the first
min(q, p+1) columns are pairwise at distance ≤ 2 (in B), and the larger colour class there
has ⌈p·min(q,p+1)/2⌉ cells (for q ≥ p+1 the p x (p+1) window has exactly p(p+1)/2 of each).

Upper bound for q = p: give every cell of the larger colour class its own colour and reuse
these colours on the other class (Proposition 20 of the paper); this uses ⌈p²/2⌉.

Upper bound for q ≥ p+1: cut the columns into blocks of width p+1 and give cell (a,b) the
label (a*, c), where c = (b−1) mod (p+1) and a* = a in even-numbered blocks, a* = p+1−a in
odd-numbered blocks. Two different cells with the same label have d = k(p+1) with k ≥ 1.
If k is odd then a+a' = p+1, |e| = |p+1−2a| ≤ p−1 < d and 2p+2−d ≤ p+1 ≤ d; if k is even
then a = a', e = 0 and d ≥ 2p+2. Either way Step 1 gives distance ≥ 3, so every label class
is odd independent. A cell with label (a*, c) has a+b ≡ a*+c+1 (mod 2) in every block (in
an odd block the row flip and the column shift each contribute p+1), so each label lies in
one colour class, and of the p(p+1) labels exactly p(p+1)/2 have each parity. Pair the
labels of the two colour classes bijectively and merge each pair: the union of two odd
independent sets with no edges and no common neighbours between them is odd independent.
This uses p(p+1)/2 colours. ∎

## Checks

* `table.py` — α_od straight from the definition (no use of claw-freeness), p ≤ 7, q ≤ 20.
* `verify.py` — α(B²) for 2 ≤ p ≤ 10, p ≤ q ≤ 34 (0 mismatches) and χ(B²) for p ≤ 6, q ≤ 16
  (upper and lower bound both confirmed by CP-SAT). Output in `verify.log`.

## Status

* Formalised in Lean 4 (`lean/BishopPQ.lean`): both formulas, upper and lower bounds, for all
  2 ≤ p ≤ q, with only the standard axioms.
* An independent adversarial review (AI referee, own brute-force code using BFS distances
  and the literal definitions) found no mathematical error; its wording fixes are applied above.
* Not refereed by a human.
* Novelty: searches (arXiv, the Queen-graph follow-up 2608.19024, the omega-institute
  repository, searches for "2-packing number" / distance-2 colouring of bishop graphs) found
  no earlier solution of Problem 31. That is absence of evidence, not a guarantee.
