"""Local question behind a possible hand proof of rho_od(r-Rook) <= 1/(2r+1):
with S containing the origin, what is the minimum number of cells on the cross of the origin
(the 4r cells a rook at the origin attacks) that have exactly ONE neighbour in S?
If the minimum is >= r for every S, discharging gives the bound.  Constraints (independence,
0/1/3 rule) are imposed only within distance D of the origin; S is free further out.
usage: local_min.py r D"""
import sys
from ortools.sat.python import cp_model
r, D = int(sys.argv[1]), int(sys.argv[2]); R = D + r; m = cp_model.CpModel()
x = {(a, b): m.NewBoolVar("") for a in range(-R, R + 1) for b in range(-R, R + 1)}
def nbrs(a, b): return [x[a + s * k, b] for k in range(1, r + 1) for s in (1, -1)] + [x[a, b + s * k] for k in range(1, r + 1) for s in (1, -1)]
one = {}
for a in range(-D, D + 1):
    for b in range(-D, D + 1):
        N = nbrs(a, b)
        for u in N: m.AddBoolOr([x[a, b].Not(), u.Not()])
        k = m.NewIntVar(0, 2, ""); z = m.NewBoolVar("")
        m.Add(sum(N) == 2 * k - z).OnlyEnforceIf(x[a, b].Not()); m.Add(k == 0).OnlyEnforceIf(z.Not())
        if (a == 0) != (b == 0) and max(abs(a), abs(b)) <= r:
            o = m.NewBoolVar(""); m.Add(sum(N) == 1).OnlyEnforceIf(o); m.Add(sum(N) != 1).OnlyEnforceIf(o.Not()); one[a, b] = o
m.Add(x[0, 0] == 1); m.Minimize(sum(one.values()))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 300; s.parameters.num_workers = 4
st = s.Solve(m); print(f"r={r} D={D}: min #type-1 cells on the cross = {int(s.ObjectiveValue())} ({s.StatusName(st)}); need >= {r}")
for b in range(D, -D - 1, -1): print("".join("X" if s.Value(x[a, b]) else ("o" if (a, b) in one and s.Value(one[a, b]) else ".") for a in range(-D, D + 1)))
