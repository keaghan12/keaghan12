"""Checks of the side claims made in note/note.tex (exact, CP-SAT).
1. alpha_od of the knight graph on small n x n boards (non-toroidal) vs 7n^2/16 and 7(n+4)^2/16.
2. The bound fails without commutativity: largest independent set containing no full
   neighbourhood in the Petersen graph, the dodecahedron and Cay(S_4, {(12),(13),(14)})."""
import itertools
from ortools.sat.python import cp_model
def solve(V, nb, odd):
    m = cp_model.CpModel(); x = {v: m.NewBoolVar("") for v in V}
    for v in V:
        N = [x[u] for u in nb[v]]
        for u in N: m.AddBoolOr([x[v].Not(), u.Not()])
        if odd:
            k = m.NewIntVar(0, len(N), ""); z = m.NewBoolVar("")
            m.Add(sum(N) == 2 * k - z).OnlyEnforceIf(x[v].Not()); m.Add(k == 0).OnlyEnforceIf(z.Not())
        else:
            m.Add(sum(N) <= len(N) - 1)
    m.Maximize(sum(x.values())); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120; s.parameters.num_workers = 4
    st = s.Solve(m); assert st == cp_model.OPTIMAL; return int(s.ObjectiveValue())
K = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
for n in range(3, 9):
    V = list(itertools.product(range(n), repeat=2))
    nb = {v: [(v[0] + a, v[1] + b) for a, b in K if 0 <= v[0] + a < n and 0 <= v[1] + b < n] for v in V}
    a = solve(V, nb, True)
    print(f"knight board {n}x{n}: alpha_od = {a};  7n^2/16 = {7*n*n/16:.2f};  7(n+4)^2/16 = {7*(n+4)**2/16:.2f}")
    assert 16 * a <= 7 * (n + 4) ** 2
# Petersen: Kneser graph K(5,2)
V = list(itertools.combinations(range(5), 2)); nb = {v: [u for u in V if not set(u) & set(v)] for v in V}
print("Petersen (r=3, n=10): max =", solve(V, nb, False), " abelian-type bound would be", 2 * 10 // 6)
# Cay(S4, {(12),(13),(14)})
V = list(itertools.permutations(range(4))); 
def sw(p, i): q = list(p); q[0], q[i] = q[i], q[0]; return tuple(q)
nb = {v: [sw(v, i) for i in (1, 2, 3)] for v in V}
print("Cay(S4,{(12),(13),(14)}) (r=3, n=24): max =", solve(V, nb, False), " abelian-type bound would be", 2 * 24 // 6)
# dodecahedron = generalized Petersen graph GP(10,2)
V = [(t, i) for t in (0, 1) for i in range(10)]
nb = {(0, i): [(0, (i + 1) % 10), (0, (i - 1) % 10), (1, i)] for i in range(10)}
nb.update({(1, i): [(1, (i + 2) % 10), (1, (i - 2) % 10), (0, i)] for i in range(10)})
print("dodecahedron (r=3, n=20): max =", solve(V, nb, False), " abelian-type bound would be", 2 * 20 // 6)
