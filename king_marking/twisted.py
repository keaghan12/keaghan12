"""A362016 on a twisted torus: p rows, q columns, where moving down p rows shifts the pattern
by s columns.  Unrolls to an ordinary (p*q/gcd(s,q)) x q torus.  usage: twisted.py p q target"""
import sys, torus
from math import gcd
from ortools.sat.python import cp_model
p, q, t = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
for s in range(q):
    m = cp_model.CpModel()
    x = [[m.NewBoolVar("") for _ in range(q)] for _ in range(p)]
    def X(r, c):
        k, r0 = divmod(r, p); return x[r0][(c - k * s) % q]     # row r = row r0 shifted right by k*s
    g = []
    for r in range(p):
        for c in range(q):
            gv = m.NewBoolVar(""); g.append(gv)
            m.AddImplication(gv, x[r][c].Not())
            m.Add(sum(X(r + a, c + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b) >= 3).OnlyEnforceIf(gv)
    m.Add(sum(g) >= t)
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = 120; sol.parameters.num_workers = 4
    st = sol.Solve(m); print("shift", s, sol.StatusName(st), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        reps = q // gcd(s, q) if s else 1
        full = [[sol.Value(x[r % p][(c - (r // p) * s) % q]) for c in range(q)] for r in range(p * reps)]
        cnt = torus.count(full)
        print(f"unrolled {len(full)}x{q} torus: good={cnt} density={cnt/(len(full)*q):.6f}")
        print("fundamental block (next block is shifted right by %d):" % s)
        print("\n".join("".join("X" if v else "." for v in row) for row in full[:p]))
        break
