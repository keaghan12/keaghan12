"""alpha_od of the knight graph on a p x q board, straight from the definition (CP-SAT). usage: alpha.py p qmax"""
import sys
from ortools.sat.python import cp_model
MOVES = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def alpha(p, q, tl=120):
    V = [(a, b) for a in range(p) for b in range(q)]
    m = cp_model.CpModel(); x = {v: m.NewBoolVar("") for v in V}
    for (a, b) in V:
        N = [x[a + da, b + db] for da, db in MOVES if 0 <= a + da < p and 0 <= b + db < q]
        for u in N: m.AddBoolOr([x[a, b].Not(), u.Not()])
        if len(N) >= 2:
            t = m.NewIntVar(0, 4, ""); z = m.NewBoolVar("")
            m.Add(sum(N) == 2 * t - z).OnlyEnforceIf(x[a, b].Not()); m.Add(t == 0).OnlyEnforceIf(z.Not())
    m.Maximize(sum(x.values())); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m); return int(s.ObjectiveValue()), st == cp_model.OPTIMAL
if __name__ == "__main__":
    p, Q = int(sys.argv[1]), int(sys.argv[2]); out = []
    for q in range(1, Q + 1):
        v, ok = alpha(p, q); out.append(str(v) + ("" if ok else "?"))
    print(p, " ".join(out), flush=True)
