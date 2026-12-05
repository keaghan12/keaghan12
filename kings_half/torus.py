"""OEIS A101201 (E. J. Ionascu): a(n) = max number of kings on the n x n TOROIDAL board
such that each king attacks at most four other kings.  a(n)/n^2 converges to its
supremum; the entry proves the limit is <= 0.608956 and conjectures a(n) ~ 3n^2/5.
Any p x q torus arrangement of density > 3/5 refutes the conjecture
(tile it to an lcm(p,q) x lcm(p,q) torus and its multiples).
usage: torus.py p q [time_limit] [workers]
"""
import sys
from ortools.sat.python import cp_model
def nbr_cells(r, c, p, q):
    return {((r + a) % p, (c + b) % q) for a in (-1, 0, 1) for b in (-1, 0, 1)} - {(r, c)}
def solve(p, q, tl=120, workers=4, target=None):
    m = cp_model.CpModel()
    x = [[m.NewBoolVar("") for _ in range(q)] for _ in range(p)]
    for r in range(p):
        for c in range(q):
            nb = [x[a][b] for a, b in nbr_cells(r, c, p, q)]
            m.Add(sum(nb) <= 4).OnlyEnforceIf(x[r][c])
    tot = sum(map(sum, x))
    if target: m.Add(tot >= target)
    else: m.Maximize(tot)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None, None, None
    X = [[s.Value(x[r][c]) for c in range(q)] for r in range(p)]
    return s.StatusName(st), sum(map(sum, X)), s.BestObjectiveBound(), X
def check(X):
    p, q = len(X), len(X[0])
    for r in range(p):
        for c in range(q):
            if X[r][c]: assert sum(X[a][b] for a, b in nbr_cells(r, c, p, q)) <= 4, (r, c)
    return sum(map(sum, X))
if __name__ == "__main__":
    p, q = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 120
    w = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    st, val, bound, X = solve(p, q, tl, w)
    assert check(X) == val
    print(f"{p}x{q} torus: {st} kings={val} (bound {bound:.0f}) density={val/(p*q):.5f}  3/5 -> {0.6*p*q:.1f}", flush=True)
    if 5 * val > 3 * p * q:
        print("DENSITY > 3/5"); print("\n".join("".join("K" if v else "." for v in row) for row in X), flush=True)
