"""Is there a colouring of an n x n patch of the infinite knight board with k colours that is proper and
satisfies the odd condition at every cell whose 8 neighbours are all inside the patch?  (necessary
conditions only; UNSAT here proves chi_so(infinite knight graph) > k.)   usage: patch.py n k"""
import sys
from ortools.sat.python import cp_model
MOVES = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def patch(n, m_, k, tl=600):
    m = cp_model.CpModel(); V = [(a, b) for a in range(n) for b in range(m_)]
    x = {(v, c): m.NewBoolVar("") for v in V for c in range(k)}
    for v in V: m.AddExactlyOne(x[v, c] for c in range(k))
    for (a, b) in V:
        N = [(a + da, b + db) for da, db in MOVES if 0 <= a + da < n and 0 <= b + db < m_]
        for c in range(k):
            for u in N: m.AddBoolOr([x[(a, b), c].Not(), x[u, c].Not()])
            if len(N) == 8:
                t = m.NewIntVar(0, 4, ""); z = m.NewBoolVar("")
                m.Add(sum(x[u, c] for u in N) == 2 * t - z); m.Add(t == 0).OnlyEnforceIf(z.Not())
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    return s.StatusName(s.Solve(m))
if __name__ == "__main__":
    k = int(sys.argv[1])
    for n in range(5, 14): print(n, k, patch(n, n, k), flush=True)
