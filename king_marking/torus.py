"""OEIS A362016: a(n) = max number of unmarked cells having >= 3 marked king-neighbours
on an n x n board.  The entry says r = limsup a(n)/n^2 lies in [2/3, 8/11) and
"It appears from the computed terms that r = 2/3".

A doubly periodic marking with density of such cells > 2/3 would refute r = 2/3
(tile the plane; boundary effects are O(n)).  We maximise on a p x q torus.
usage: torus.py p q [time_limit]
"""
import sys
from ortools.sat.python import cp_model
def solve(p, q, tl=120, workers=4):
    m = cp_model.CpModel()
    x = [[m.NewBoolVar(f"x{r}_{c}") for c in range(q)] for r in range(p)]
    g = [[m.NewBoolVar(f"g{r}_{c}") for c in range(q)] for r in range(p)]
    for r in range(p):
        for c in range(q):
            nb = [x[(r + a) % p][(c + b) % q] for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
            m.AddImplication(g[r][c], x[r][c].Not())
            m.Add(sum(nb) >= 3).OnlyEnforceIf(g[r][c])
    m.Add(x[0][0] == 1)   # translation symmetry breaking
    m.Maximize(sum(sum(row) for row in g))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    st = s.Solve(m)
    X = [[s.Value(x[r][c]) for c in range(q)] for r in range(p)]
    return s.StatusName(st), int(s.ObjectiveValue()), s.BestObjectiveBound(), X
def count(X):
    """independent recount on the torus (requires p,q >= 3 so the 8 neighbours are distinct)"""
    p, q = len(X), len(X[0])
    return sum(1 for r in range(p) for c in range(q) if not X[r][c] and
               sum(X[(r + a) % p][(c + b) % q] for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b) >= 3)
if __name__ == "__main__":
    p, q = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 120
    st, val, bound, X = solve(p, q, tl)
    assert count(X) == val
    print(f"{p}x{q} torus: {st} good={val} (bound {bound:.0f}) density={val/(p*q):.4f}  vs 2/3={2*p*q/3:.2f}", flush=True)
    if 3 * val > 2 * p * q:
        print("DENSITY > 2/3:"); print("\n".join("".join("X" if v else "." for v in row) for row in X))
