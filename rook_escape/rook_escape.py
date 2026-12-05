"""OEIS A335445: maximum number of rooks on an n x n board such that every rook can
reach the edge of the board (through empty squares) without any other rook moving.
Equivalently n^2 minus the smallest set D of "corridor" cells such that every component
of D touches the border and every non-corridor cell is on the border or orthogonally
adjacent to a corridor cell.

Conjecture (A. Howroyd, Nov 29 2026): equality holds in
   a(3k) >= 2k(3k+1),  a(3k+1) >= 6k^2+6k+1,  a(3k+2) >= (2k+1)(3k+4).
usage: rook_escape.py n [target_rooks|max] [time_limit]
"""
import sys
from ortools.sat.python import cp_model
def conj(n):
    k, r = divmod(n, 3)
    return (2 * k * (3 * k + 1), 6 * k * k + 6 * k + 1, (2 * k + 1) * (3 * k + 4))[r]
def nbrs(n, r, c):
    return [(r + a, c + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + a < n and 0 <= c + b < n]
def solve(n, target=None, tl=600, workers=4, hint=None):
    m = cp_model.CpModel()
    cells = [(r, c) for r in range(n) for c in range(n)]
    border = lambda r, c: r in (0, n - 1) or c in (0, n - 1)
    d = {p: m.NewBoolVar(f"d{p}") for p in cells}
    M = n * n // 2
    lev = {p: m.NewIntVar(0, M, f"l{p}") for p in cells}
    for p in cells:
        nb = nbrs(n, *p)
        if not border(*p):
            m.AddBoolOr([d[p]] + [d[q] for q in nb])               # rook needs an adjacent corridor
            par = []
            for q in nb:                                           # corridor needs a parent closer to the border
                a = m.NewBoolVar(f"p{p}{q}")
                m.AddImplication(a, d[q]); m.AddImplication(a, d[p])
                m.Add(lev[p] >= lev[q] + 1).OnlyEnforceIf(a)
                par.append(a)
            m.Add(sum(par) >= 1).OnlyEnforceIf(d[p])
    rooks = n * n - sum(d.values())
    if target: m.Add(rooks >= target)
    else: m.Maximize(rooks)
    if hint:
        for p in cells: m.AddHint(d[p], hint[p[0]][p[1]])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return s.StatusName(st), [[s.Value(d[(r, c)]) for c in range(n)] for r in range(n)]
    return s.StatusName(st), None
def verify(n, D):
    """independent check; returns number of rooks"""
    seen = set(); stack = [(r, c) for r in range(n) for c in range(n) if D[r][c] and (r in (0, n - 1) or c in (0, n - 1))]
    seen.update(stack)
    while stack:
        p = stack.pop()
        for q in nbrs(n, *p):
            if D[q[0]][q[1]] and q not in seen: seen.add(q); stack.append(q)
    rooks = 0
    for r in range(n):
        for c in range(n):
            if D[r][c]: continue           # empty square (need not itself be connected)
            rooks += 1
            assert r in (0, n - 1) or c in (0, n - 1) or any(q in seen for q in nbrs(n, r, c)), (r, c)
    return rooks
if __name__ == "__main__":
    n = int(sys.argv[1]); target = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "max" else None
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    st, D = solve(n, target, tl)
    print(f"n={n} target={target} status={st} rooks={verify(n, D) if D else None} conjectured={conj(n)}", flush=True)
    if D: print("\n".join("".join("." if v else "X" for v in row) for row in D))
