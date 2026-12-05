"""Odd independent sets in the r-Rook graph (rook moves limited to distance r) on a p x q
torus.  arXiv:2510.01897 Theorem 19: 1/(2r+1) <= rho_od <= 3/(4r+3) for the infinite graph.
usage: torus.py r pmax [tl]   -- exact maximum for all tori p x q, 2r+1 <= p <= q <= pmax"""
import sys
from fractions import Fraction
from ortools.sat.python import cp_model
def best(r, p, q, tl=60, allowed_even=False):
    m = cp_model.CpModel(); x = [[m.NewBoolVar("") for _ in range(q)] for _ in range(p)]
    for a in range(p):
        for b in range(q):
            N = [x[(a + s * i) % p][b] for i in range(1, r + 1) for s in (1, -1)] + \
                [x[a][(b + s * i) % q] for i in range(1, r + 1) for s in (1, -1)]
            for u in N: m.AddBoolOr([x[a][b].Not(), u.Not()])
            k = m.NewIntVar(0, 2, ""); z = m.NewBoolVar("")
            m.Add(sum(N) == 2 * k - z).OnlyEnforceIf(x[a][b].Not()); m.Add(k == 0).OnlyEnforceIf(z.Not())
    m.Add(x[0][0] == 1)
    m.Maximize(sum(sum(row) for row in x)); s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return 0, True, None
    return int(s.ObjectiveValue()), st == cp_model.OPTIMAL, [[s.Value(v) for v in row] for row in x]
if __name__ == "__main__":
    r, pmax = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    top = Fraction(0)
    for p in range(2 * r + 1, pmax + 1):
        for q in range(p, pmax + 1):
            v, opt, sol = best(r, p, q, tl); d = Fraction(v, p * q)
            flag = ""
            if d > top: top = d; flag = "  <-- new best"
            print(f"r={r} torus {p}x{q}: {v}{'' if opt else '?'}  density {d} = {float(d):.4f}{flag}", flush=True)
            if flag and sol: print("\n".join("".join("X" if c else "." for c in row) for row in sol), flush=True)
    print(f"best density found {top} = {float(top):.5f}; paper: 1/(2r+1) = {1/(2*r+1):.5f}, 3/(4r+3) = {3/(4*r+3):.5f}")
