"""The 3-Rook graph (rook moves of length <= 3) has odd independence density exactly 1/5.
Lower bound: S = {(x,y) : x + 2y = 0 mod 5}.  Every cell outside S is attacked by exactly
three cells of S, and no two cells of S attack each other.  Upper bound: 3/(4r+3) = 1/5
(arXiv:2510.01897, Theorem 19).  The paper's lower bound for r = 3 is 1/7.
Brute-force check on the 10 x 10 torus (on which S is periodic and rook moves of length <= 3
are distinct)."""
n, r = 10, 3
S = {(x, y) for x in range(n) for y in range(n) if (x + 2 * y) % 5 == 0}
seen = set()
for x in range(n):
    for y in range(n):
        nb = sum(((x + s * k) % n, y) in S for k in range(1, r + 1) for s in (1, -1)) + \
             sum((x, (y + s * k) % n) in S for k in range(1, r + 1) for s in (1, -1))
        if (x, y) in S: assert nb == 0
        else: seen.add(nb); assert nb in (0, 1, 3)
print(f"|S| = {len(S)} of {n*n} (density 1/5); attack counts on cells outside S: {sorted(seen)}  OK")
for y in range(5): print("".join("X" if (x, y) in S else "." for x in range(10)))
