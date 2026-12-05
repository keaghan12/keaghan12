"""Stress test of the general bound: in a Cayley graph of a finite abelian group with a
symmetric generating set of size r >= 3, an independent set S such that no vertex has ALL
its r neighbours in S satisfies |S| <= (r-1)/(2r) * |V|.
Exact maximum by CP-SAT on random Cayley graphs of Z_a x Z_b, and on knight / grid tori."""
import random, sys, itertools
from ortools.sat.python import cp_model
def best(a, b, gens, tl=60):
    V = list(itertools.product(range(a), range(b))); m = cp_model.CpModel()
    x = {v: m.NewBoolVar("") for v in V}
    nb = lambda v: {((v[0] + g[0]) % a, (v[1] + g[1]) % b) for g in gens}
    for v in V:
        N = nb(v)
        assert v not in N and len(N) == len(gens)
        for u in N: m.AddBoolOr([x[v].Not(), x[u].Not()])
        m.Add(sum(x[u] for u in N) <= len(N) - 1)
    m.Maximize(sum(x.values())); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m); return int(s.ObjectiveValue()), st == cp_model.OPTIMAL
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1); worst = 0
tests = [(8, 8, [(1, 2), (2, 1)]), (4, 4, [(0, 1), (1, 0)]), (8, 8, [(0, 1), (1, 0)]), (6, 10, [(1, 2), (2, 1)]), (8, 4, [(0, 1), (1, 0)])]
for _ in range(60):
    a, b = random.randint(1, 7), random.randint(2, 8); k = random.randint(2, 4)
    tests.append((a, b, [(random.randrange(a), random.randrange(b)) for _ in range(k)]))
for a, b, half in tests:
    gens = set()
    for g in half: gens |= {(g[0] % a, g[1] % b), (-g[0] % a, -g[1] % b)}
    gens.discard((0, 0)); r = len(gens)
    if r < 3: continue
    val, opt = best(a, b, sorted(gens)); n = a * b; ratio = val * 2 * r / ((r - 1) * n); worst = max(worst, ratio)
    print(f"Z_{a} x Z_{b} gens {sorted(gens)} r={r}: max |S| = {val}{'' if opt else ' (not proved optimal)'}  bound {(r-1)*n/(2*r):.2f}  {'TIGHT' if ratio == 1 else ''}")
    assert val * 2 * r <= (r - 1) * n, "COUNTEREXAMPLE"
print("largest max/bound ratio:", worst)
