"""Longest induced cycle ("snake cycle") in the n x n king graph, via CP-SAT.

OEIS A357501.  Beluhov (2023) proved the values for n = 0,3 (mod 4) and wrote that
experimental data suggests perhaps
    a(n) = (n^2-5)/2  for n = 1 (mod 4), n >= 13
    a(n) = n^2/2 - 3  for n = 2 (mod 4), n >= 14.
This script searches for an induced cycle with at least `target` cells.

usage: snake_cycle.py n [target] [time_limit_s] [sym]
  sym = none | rot180 | rot90   (restrict the search to symmetric cycles)
"""
import sys
from ortools.sat.python import cp_model

def solve(n, target=None, tl=600, sym="none", workers=4, log=False):
    m = cp_model.CpModel()
    cells = [(r, c) for r in range(n) for c in range(n)]
    idx = {rc: i for i, rc in enumerate(cells)}
    x = [m.NewBoolVar(f"x{i}") for i in range(len(cells))]
    arcs = []
    arcvar = {}
    for (r, c) in cells:
        i = idx[(r, c)]
        arcs.append((i, i, x[i].Not()))          # self loop = cell unused
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if (dr or dc) and (r + dr, c + dc) in idx:
                    j = idx[(r + dr, c + dc)]
                    v = m.NewBoolVar(f"a{i}_{j}")
                    arcvar[(i, j)] = v
                    arcs.append((i, j, v))
    m.AddCircuit(arcs)
    for (i, j), v in arcvar.items():
        if i < j:
            w = arcvar[(j, i)]
            # induced: two adjacent used cells must be consecutive on the cycle
            m.AddBoolOr([x[i].Not(), x[j].Not(), v, w])
            m.AddBoolOr([v.Not(), w.Not()])       # no 2-cycles
    # redundant: each used cell has exactly two used neighbours
    for (r, c) in cells:
        i = idx[(r, c)]
        nb = [x[idx[(r + dr, c + dc)]] for dr in (-1, 0, 1) for dc in (-1, 0, 1)
              if (dr or dc) and (r + dr, c + dc) in idx]
        m.Add(sum(nb) == 2).OnlyEnforceIf(x[i])
    # redundant: at most 2 used cells in any 2x2 block (3 would form a triangle)
    for r in range(n - 1):
        for c in range(n - 1):
            m.Add(x[idx[(r, c)]] + x[idx[(r + 1, c)]] + x[idx[(r, c + 1)]] + x[idx[(r + 1, c + 1)]] <= 2)
    if sym in ("rot180", "rot90"):
        for (r, c) in cells:
            m.Add(x[idx[(r, c)]] == x[idx[(n - 1 - r, n - 1 - c)]])
            if sym == "rot90":
                m.Add(x[idx[(r, c)]] == x[idx[(c, n - 1 - r)]])
    if target is not None:
        m.Add(sum(x) >= target)
    else:
        m.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = workers
    s.parameters.log_search_progress = log
    st = s.Solve(m)
    name = s.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        used = [[s.Value(x[idx[(r, c)]]) for c in range(n)] for r in range(n)]
        return name, sum(map(sum, used)), used, s.WallTime()
    return name, None, None, s.WallTime()

def verify(n, used):
    """Independent check that `used` is a single induced cycle; returns its length."""
    S = {(r, c) for r in range(n) for c in range(n) if used[r][c]}
    def nb(p):
        return [(p[0] + a, p[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1)
                if (a or b) and (p[0] + a, p[1] + b) in S]
    assert all(len(nb(p)) == 2 for p in S), "not 2-regular"
    start = next(iter(S)); seen = {start}; stack = [start]
    while stack:
        for q in nb(stack.pop()):
            if q not in seen:
                seen.add(q); stack.append(q)
    assert seen == S, "not connected"
    return len(S)

if __name__ == "__main__":
    n = int(sys.argv[1])
    target = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "max" else None
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    sym = sys.argv[4] if len(sys.argv) > 4 else "none"
    name, val, used, t = solve(n, target, tl, sym)
    print(f"n={n} target={target} sym={sym} status={name} value={val} time={t:.1f}s", flush=True)
    if used:
        print("verified length", verify(n, used))
        for row in used:
            print("".join("#" if v else "." for v in row))
