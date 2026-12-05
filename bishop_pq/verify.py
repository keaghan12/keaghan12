"""Independent check of the formulas for the p x q bishop graph (2 <= p <= q):
     alpha_od = 2*floor((q-1)/(p+1)) + 2          chi_so = ceil(p*min(q,p+1)/2)   [tested]
via G^2 (the graph is claw-free, so odd independent = pairwise distance >= 3)."""
import sys, itertools
from ortools.sat.python import cp_model
def comps(p, q):
    out = []
    for c in (0, 1):
        V = [(a, b) for a in range(p) for b in range(q) if (a + b) % 2 == c]
        adj = {v: {u for u in V if u != v and abs(u[0]-v[0]) == abs(u[1]-v[1])} for v in V}
        sq = {v: (adj[v] | {w for u in adj[v] for w in adj[u]}) - {v} for v in V}
        out.append((V, sq))
    return out
def packing(V, sq):
    m = cp_model.CpModel(); x = {v: m.NewBoolVar("") for v in V}
    for v in V:
        for u in sq[v]:
            if u > v: m.AddBoolOr([x[v].Not(), x[u].Not()])
    m.Maximize(sum(x.values())); s = cp_model.CpSolver(); s.parameters.num_workers = 2
    assert s.Solve(m) == cp_model.OPTIMAL; return int(s.ObjectiveValue())
def colourable(V, sq, k):
    m = cp_model.CpModel(); c = {v: m.NewIntVar(0, k - 1, "") for v in V}
    for v in V:
        for u in sq[v]:
            if u > v: m.Add(c[v] != c[u])
    s = cp_model.CpSolver(); s.parameters.num_workers = 2; s.parameters.max_time_in_seconds = 120
    st = s.Solve(m); return {cp_model.OPTIMAL: True, cp_model.FEASIBLE: True, cp_model.INFEASIBLE: False}.get(st)
P, Q, CP, CQ = map(int, sys.argv[1:5]); bad = 0
for p in range(2, P + 1):
    for q in range(p, Q + 1):
        cs = comps(p, q); a = sum(packing(*c) for c in cs); f = 2 * ((q - 1) // (p + 1)) + 2
        if a != f: bad += 1; print("ALPHA MISMATCH", p, q, a, f)
print("alpha_od formula checked for 2<=p<=%d, p<=q<=%d: %d mismatches" % (P, Q, bad))
for p in range(2, CP + 1):
    row = []
    for q in range(p, CQ + 1):
        k = (p * min(q, p + 1) + 1) // 2; cs = comps(p, q)
        up = all(colourable(V, sq, k) for V, sq in cs); lo = any(colourable(V, sq, k - 1) is False for V, sq in cs)
        row.append(f"{k}{'' if up and lo else '!(' + str(up) + ',' + str(lo) + ')'}")
    print("chi_so p=%d q=%d..%d:" % (p, p, CQ), " ".join(row), flush=True)
