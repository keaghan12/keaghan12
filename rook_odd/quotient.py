"""Periodic odd independent sets in the r-Rook graph: S is a union of cosets of a sublattice
L of Z^2 (all period lattices of index m, including "twisted" ones).  For each L the exact
maximum number of cosets is found by CP-SAT on the quotient Z^2/L.
usage: quotient.py r mmin mmax [tl]"""
import sys
from fractions import Fraction
from ortools.sat.python import cp_model
def solve(r, a, b, c, tl):
    def key(x, y):
        q, yy = divmod(y, c); return ((x - b * q) % a) * c + yy
    moves = [(s * k, 0) for k in range(1, r + 1) for s in (1, -1)] + [(0, s * k) for k in range(1, r + 1) for s in (1, -1)]
    if any(key(*mv) == 0 for mv in moves): return 0, None
    m = cp_model.CpModel(); n = a * c; x = [m.NewBoolVar("") for _ in range(n)]
    for u in range(a):
        for v in range(c):
            N = [x[key(u + dx, v + dy)] for dx, dy in moves]; me = x[key(u, v)]
            for t in set(map(id, N)): pass
            for t in N: m.AddBoolOr([me.Not(), t.Not()])
            k = m.NewIntVar(0, 2, ""); z = m.NewBoolVar("")
            m.Add(sum(N) == 2 * k - z).OnlyEnforceIf(me.Not()); m.Add(k == 0).OnlyEnforceIf(z.Not())
    m.Add(x[0] == 1); m.Maximize(sum(x)); s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return 0, None
    return int(s.ObjectiveValue()), [(u, v) for u in range(a) for v in range(c) if s.Value(x[key(u, v)])]
if __name__ == "__main__":
    r, m0, m1 = map(int, sys.argv[1:4]); tl = float(sys.argv[4]) if len(sys.argv) > 4 else 20
    best = Fraction(0); lo, hi = Fraction(1, 2 * r + 1), Fraction(3, 4 * r + 3)
    for m in range(m0, m1 + 1):
        for a in range(1, m + 1):
            if m % a: continue
            c = m // a
            for b in range(a):
                val, cos = solve(r, a, b, c, tl); d = Fraction(val, m)
                if d > best:
                    best = d
                    print(f"r={r} index {m} basis ({a},0),({b},{c}): {val} cosets, density {d} = {float(d):.5f}  [paper {lo} .. {hi}]"
                          + ("  ABOVE the paper's lower bound" if d > lo else "") + ("  = UPPER BOUND" if d == hi else ""), flush=True)
                    print("   cosets:", cos, flush=True)
    print(f"r={r}: best density over all period lattices of index {m0}..{m1}: {best} = {float(best):.5f}; paper [{float(lo):.5f}, {float(hi):.5f}]", flush=True)
