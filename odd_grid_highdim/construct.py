"""Odd independent sets of density 1/2 - 1/(4d) in the d-dimensional grid Z^d  (d >= 1).

Refutes Conjecture 28 of arXiv:2510.01897 (Caro, Petrusevski, Skrekovski, Tuza), which says
that the odd independence density of Z^d tends to 1/3 as d -> infinity: it tends to 1/2.

  B = { x in Z^d : (1*x_1 + 3*x_2 + ... + (2d-1)*x_d) mod 4d  in {0, 1} }
  S = { x in Z^d : x_1+...+x_d even, x not in B }

Why it works.  The 2d neighbours of x change the weighted sum by +-1, +-3, ..., +-(2d-1),
i.e. by every odd residue mod 4d exactly once, so EVERY vertex has exactly one neighbour in B.
S is independent (all its points have even coordinate sum).  A vertex v outside S is either
 - odd: all 2d neighbours are even, exactly one of them is in B, so v has 2d-1 neighbours in S;
 - even and in B: its neighbours are odd, so it has 0 neighbours in S.
Both 2d-1 and 0 are allowed.  B has density 1/(2d), half of it on even points, hence
density(S) = 1/2 - 1/(4d).

This script checks the claim by brute force on the torus (Z_{4d})^d, on which S is periodic."""
import sys, itertools
from fractions import Fraction
def check(d):
    m = 4 * d
    inS = lambda x: sum(x) % 2 == 0 and sum((2 * i + 1) * x[i] for i in range(d)) % m not in (0, 1)
    size = 0; seen = set()
    for x in itertools.product(range(m), repeat=d):
        nb = 0
        for i in range(d):
            for s in (1, -1):
                y = list(x); y[i] = (y[i] + s) % m; nb += inS(y)
        if inS(x):
            size += 1; assert nb == 0, "not independent"
        else:
            assert nb == 0 or nb % 2 == 1, "parity violated"; seen.add(nb)
    dens = Fraction(size, m ** d); assert dens == Fraction(1, 2) - Fraction(1, 4 * d)
    print(f"d={d}: torus (Z_{m})^{d}, |S|={size}, density {dens} = 1/2 - 1/{4*d}; neighbour counts seen outside S: {sorted(seen)}  OK")
for d in range(1, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 5): check(d)
