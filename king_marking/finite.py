"""Finite-board checks for A362016.
  finite.py exact N        -> exact a(n) for n=1..N via CP-SAT (compare with OEIS data)
  finite.py tile           -> tile periodic patterns over n x n boards and count good cells
"""
import sys
from ortools.sat.python import cp_model
OEIS = [0, 1, 4, 8, 13, 20, 28, 38, 50, 61, 75, 90, 108, 124, 139]
def good_count(X):
    n = len(X); m = len(X[0]); tot = 0
    for r in range(n):
        for c in range(m):
            if X[r][c]: continue
            k = sum(X[r + a][c + b] for a in (-1, 0, 1) for b in (-1, 0, 1)
                    if (a or b) and 0 <= r + a < n and 0 <= c + b < m)
            tot += k >= 3
    return tot
def exact(n, tl=120):
    m = cp_model.CpModel()
    x = [[m.NewBoolVar("") for _ in range(n)] for _ in range(n)]
    g = [[m.NewBoolVar("") for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for c in range(n):
            nb = [x[r + a][c + b] for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and 0 <= r + a < n and 0 <= c + b < n]
            m.AddImplication(g[r][c], x[r][c].Not()); m.Add(sum(nb) >= 3).OnlyEnforceIf(g[r][c])
    m.Maximize(sum(map(sum, g)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m); return s.StatusName(st), int(s.ObjectiveValue())
PATTERNS = {
 "5x5 (17/25)": ["X.X.X", ".....", "X.XX.", "X....", "..X.."],
 "8x8 (44/64)": ["X....X..", "X..X....", ".X.X.XX.", ".......X", ".XX.X...", "....X.XX", ".X......", "..XX.X.X"],
}
if __name__ == "__main__":
    if sys.argv[1] == "exact":
        for n in range(1, int(sys.argv[2]) + 1):
            st, v = exact(n); print(n, st, v, "OEIS", OEIS[n - 1], "OK" if v == OEIS[n - 1] else "MISMATCH", flush=True)
    else:
        for name, P in PATTERNS.items():
            p, q = len(P), len(P[0]); first = None
            for n in list(range(5, 200)) + [500, 1000]:
                best = max(good_count([[P[(r + dr) % p][(c + dc) % q] == "X" for c in range(n)] for r in range(n)])
                           for dr in range(p) for dc in range(q)) if n < 200 else \
                       good_count([[P[r % p][c % q] == "X" for c in range(n)] for r in range(n)])
                if first is None and 3 * best > 2 * n * n: first = (n, best)
                if n in (50, 100, 199, 500, 1000): print(f"  {name}: n={n} good>={best} ratio={best/n/n:.4f}")
            print(name, "first n where plain tiling exceeds 2n^2/3:", first)
