"""Problem 31 of arXiv:2510.01897: odd independence number of the bishop graph on a p x q
board.  Exact values by CP-SAT, straight from the definition (independent; every other square
is attacked by 0 or an odd number of chosen squares).   usage: table.py pmax qmax"""
import sys
from ortools.sat.python import cp_model
def alpha_od(p, q):
    V = [(a, b) for a in range(p) for b in range(q)]
    nb = {v: [u for u in V if u != v and abs(u[0] - v[0]) == abs(u[1] - v[1])] for v in V}
    m = cp_model.CpModel(); x = {v: m.NewBoolVar("") for v in V}
    for v in V:
        N = [x[u] for u in nb[v]]
        for u in N: m.AddBoolOr([x[v].Not(), u.Not()])
        k = m.NewIntVar(0, len(N), ""); z = m.NewBoolVar("")
        m.Add(sum(N) == 2 * k - z).OnlyEnforceIf(x[v].Not()); m.Add(k == 0).OnlyEnforceIf(z.Not())
    m.Maximize(sum(x.values())); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 60; s.parameters.num_workers = 2
    st = s.Solve(m); return int(s.ObjectiveValue()), st == cp_model.OPTIMAL
if __name__ == "__main__":
    P, Q = int(sys.argv[1]), int(sys.argv[2])
    print("p\\q " + " ".join(f"{q:3d}" for q in range(1, Q + 1)))
    for p in range(1, P + 1):
        row = []
        for q in range(1, Q + 1):
            if q < p: row.append("  ."); continue
            v, opt = alpha_od(p, q); row.append(f"{v:3d}" + ("" if opt else "?"))
        print(f"{p:3d} " + " ".join(row), flush=True)
