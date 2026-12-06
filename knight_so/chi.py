"""Strong odd colourings of knight graphs (Problem 32 of arXiv:2510.01897), by CP-SAT, straight
from the definition: proper, and in every neighbourhood each colour occurs 0 or an odd number of times.
usage: chi.py board p q k [tl]   |   chi.py torus p q k [tl]"""
import sys
from ortools.sat.python import cp_model
MOVES = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def nbrs(kind, p, q, a, b):
    out = []
    for da, db in MOVES:
        x, y = a + da, b + db
        if kind == "torus": out.append((x % p, y % q))
        elif 0 <= x < p and 0 <= y < q: out.append((x, y))
    return out
def colour(kind, p, q, k, tl=60):
    m = cp_model.CpModel(); V = [(a, b) for a in range(p) for b in range(q)]
    x = {(v, c): m.NewBoolVar("") for v in V for c in range(k)}
    for v in V: m.AddExactlyOne(x[v, c] for c in range(k))
    for v in V:
        N = nbrs(kind, p, q, *v)
        for c in range(k):
            for u in set(N): m.AddBoolOr([x[v, c].Not(), x[u, c].Not()])
            if len(N) >= 2:
                t = m.NewIntVar(0, len(N) // 2 + 1, ""); z = m.NewBoolVar("")
                m.Add(sum(x[u, c] for u in N) == 2 * t - z); m.Add(t == 0).OnlyEnforceIf(z.Not())
    m.Add(x[V[0], 0] == 1)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [[next(c for c in range(k) if s.Value(x[(a, b), c])) for b in range(q)] for a in range(p)]
    return False if st == cp_model.INFEASIBLE else None
def chi(kind, p, q, tl=60, kmax=12):
    for k in range(1, kmax + 1):
        r = colour(kind, p, q, k, tl)
        if r is None: return f"{k}?"
        if r: return k
if __name__ == "__main__":
    if sys.argv[1] == "table":
        P, Q = int(sys.argv[2]), int(sys.argv[3])
        for p in range(1, P + 1): print(p, [chi("board", p, q, 30) for q in range(p, Q + 1)], flush=True)
    else:
        kind, p, q, k = sys.argv[1], *map(int, sys.argv[2:5]); r = colour(kind, p, q, k, float(sys.argv[5]) if len(sys.argv) > 5 else 60)
        print(kind, p, q, k, "->", "colourable" if r else r)
        if r:
            for row in r: print(" ".join(map(str, row)))
