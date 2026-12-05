"""Lattice odd independent sets in the infinite r-Rook graph.
S = a sublattice L of Z^2 of index m (density 1/m), given in Hermite normal form by the
basis (a,0),(b,c) with a*c = m, 0 <= b < a.  S is odd independent iff no rook move lies in L
and every non-zero coset v + L has 0, 1 or 3 rook moves k with v + k in L.
Prints, for each r, the smallest valid index m (largest lattice density) and compares with
the bounds 1/(2r+1) <= rho_od <= 3/(4r+3) of arXiv:2510.01897, Theorem 19.
usage: lattice.py rmax"""
import sys
from fractions import Fraction
def valid(r, a, b, c):
    # coset of (x,y): y mod c, then (x - b*(y//c)) mod a
    def key(x, y):
        q, yy = divmod(y, c); return ((x - b * q) % a, yy)
    moves = [(s * k, 0) for k in range(1, r + 1) for s in (1, -1)] + [(0, s * k) for k in range(1, r + 1) for s in (1, -1)]
    if any(key(*mv) == (0, 0) for mv in moves): return False
    for x in range(a):
        for y in range(c):
            if (x, y) == (0, 0): continue
            n = sum(key(x + dx, y + dy) == (0, 0) for dx, dy in moves)
            if n not in (0, 1, 3): return False
    return True
for r in range(1, int(sys.argv[1]) + 1):
    found = None
    for m in range(r + 1, 4 * r + 3):
        for a in range(1, m + 1):
            if m % a: continue
            c = m // a
            for b in range(a):
                if valid(r, a, b, c): found = (m, a, b, c); break
            if found: break
        if found: break
    if not found: print(f'r={r}: no lattice'); continue
    m, a, b, c = found; lo, hi = Fraction(1, 2 * r + 1), Fraction(3, 4 * r + 3)
    note = "= paper's upper bound: EXACT" if Fraction(1, m) == hi else ("> paper's lower bound" if Fraction(1, m) > lo else ("= paper's lower bound" if Fraction(1, m) == lo else "below paper's lower bound"))
    print(f"r={r}: best lattice index {m} (basis ({a},0),({b},{c})), density 1/{m} = {1/m:.4f};  paper: [{lo}, {hi}] = [{float(lo):.4f}, {float(hi):.4f}]  {note}", flush=True)
