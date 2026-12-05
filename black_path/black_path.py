"""OEIS A075855: maximum number of black squares on an n x n chessboard (black corner)
that can be covered by a single path moving between diagonally adjacent black squares.
Conjecture (2002): for even n, a(n) = (n^2 - n + 2)/2.   CP-SAT longest-path search.
usage: black_path.py n [target] [time_limit]
"""
import sys
from ortools.sat.python import cp_model
def solve(n, target=None, tl=600):
    cells = [(r, c) for r in range(n) for c in range(n) if (r + c) % 2 == 0]
    idx = {p: i + 1 for i, p in enumerate(cells)}          # node 0 = dummy closing the path
    m = cp_model.CpModel(); arcs = []; x = {}
    for p, i in idx.items():
        x[i] = m.NewBoolVar(f"x{i}")
        arcs.append((i, i, x[i].Not()))
        arcs.append((0, i, m.NewBoolVar(f"s{i}"))); arcs.append((i, 0, m.NewBoolVar(f"e{i}")))
        for dr in (-1, 1):
            for dc in (-1, 1):
                q = (p[0] + dr, p[1] + dc)
                if q in idx: arcs.append((i, idx[q], m.NewBoolVar(f"a{i}_{idx[q]}")))
    m.AddCircuit(arcs)
    tot = sum(x.values())
    if target: m.Add(tot >= target)
    else: m.Maximize(tot)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        nxt = {a: b for a, b, v in arcs if a != b and s.Value(v)}
        path = []; cur = nxt[0]
        while cur != 0: path.append(cells[cur - 1]); cur = nxt[cur]
        return s.StatusName(st), path
    return s.StatusName(st), None
def verify(n, path):
    assert len(set(path)) == len(path)
    assert all(0 <= r < n and 0 <= c < n and (r + c) % 2 == 0 for r, c in path)
    assert all(abs(a[0] - b[0]) == 1 and abs(a[1] - b[1]) == 1 for a, b in zip(path, path[1:]))
    return len(path)
if __name__ == "__main__":
    n = int(sys.argv[1]); target = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "max" else None
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    st, path = solve(n, target, tl)
    conj = (n * n - n + 2) // 2 if n % 2 == 0 else (n - 1) ** 2 // 2 + 1
    print(f"n={n} status={st} length={verify(n, path) if path else None} conjectured={conj}", flush=True)
    if path:
        g = [["." if (r + c) % 2 else "x" for c in range(n)] for r in range(n)]
        for k, (r, c) in enumerate(path): g[r][c] = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"[k % 62]
        print("\n".join("".join(row) for row in g)); print(path)
