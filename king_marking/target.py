import sys, torus
from ortools.sat.python import cp_model
p, q, t, tl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
m = cp_model.CpModel()
x = [[m.NewBoolVar("") for _ in range(q)] for _ in range(p)]; g = [[m.NewBoolVar("") for _ in range(q)] for _ in range(p)]
for r in range(p):
    for c in range(q):
        nb = [x[(r + a) % p][(c + b) % q] for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
        m.AddImplication(g[r][c], x[r][c].Not()); m.Add(sum(nb) >= 3).OnlyEnforceIf(g[r][c])
m.Add(sum(map(sum, g)) >= t)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
st = s.Solve(m); print(p, q, t, s.StatusName(st), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    X = [[s.Value(x[r][c]) for c in range(q)] for r in range(p)]
    print("recount", torus.count(X)); print("\n".join("".join("X" if v else "." for v in row) for row in X))
