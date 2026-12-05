"""A362016: r = 9/13 exactly.
Observation: if G is the set of good cells (unmarked, >= 3 marked king-neighbours) then every
cell of G has >= 3 neighbours outside G, i.e. at most 5 neighbours in G: G is a 5-dependent
set of kings.  Conversely, marking the complement of any 5-dependent set makes all of its
cells good.  So r equals the 5-dependent king density tau_5, which is 9/13
(upper bound: density_lp/cert_k5_4x4.json; also directly density_lp/cert_marking_4x4.json).
This script checks the lower-bound pattern on the 13 x 13 torus: unmarked cells are those
with (5x + y) mod 13 in {0,1,2,3,4,5,6,8,11}."""
A = {0, 1, 2, 3, 4, 5, 6, 8, 11}; n = 13
marked = [[(5 * x + y) % n not in A for y in range(n)] for x in range(n)]
good = sum(1 for x in range(n) for y in range(n) if not marked[x][y] and
           sum(marked[(x + a) % n][(y + b) % n] for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b) >= 3)
print(f"good cells on the 13x13 torus: {good} of {n*n} = density {good}/{n*n}"); assert good * 13 == 9 * n * n
for x in range(n): print("".join("X" if marked[x][y] else "." for y in range(n)))
