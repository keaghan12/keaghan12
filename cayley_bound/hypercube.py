"""Odd independence number of the hypercube Q_d, d even (Problem 40 of arXiv:2509.20763).
Exact value by CP-SAT, compared with
   upper bound  (1/2 - 1/(2d)) 2^d        (general Cayley bound, README.md)
   lower bound  (1/2 - 1/(2q)) 2^d,  q = largest power of two <= d   (construction below)
usage: hypercube.py d [time_limit]"""
import sys
from ortools.sat.python import cp_model
def construction(d):
    q = 1
    while 2 * q <= d: q *= 2
    m = q.bit_length() - 1                       # q = 2^m; column i of H is (i, 1) in Z_2^m x Z_2
    def inS(x):
        if bin(x).count("1") % 2: return False
        syn = 0; par = 0
        for i in range(q):
            if (x >> i) & 1: syn ^= i; par ^= 1
        return not (syn == 0)                    # prefix in C  <=>  H*prefix in {(0,0),(0,1)}  <=>  syn == 0
    S = [x for x in range(1 << d) if inS(x)]; Sset = set(S)
    for x in range(1 << d):
        nb = sum((x ^ (1 << i)) in Sset for i in range(d))
        assert (nb == 0) if x in Sset else (nb == 0 or nb % 2 == 1)
    return len(S)
def exact(d, tl):
    m = cp_model.CpModel(); n = 1 << d; x = [m.NewBoolVar("") for _ in range(n)]
    for v in range(n):
        N = [x[v ^ (1 << i)] for i in range(d)]
        for u in N: m.AddBoolOr([x[v].Not(), u.Not()])
        k = m.NewIntVar(0, d // 2, ""); z = m.NewBoolVar("")      # v outside S: count is 0 or odd
        m.Add(sum(N) == 2 * k - z).OnlyEnforceIf(x[v].Not()); m.Add(k == 0).OnlyEnforceIf(z.Not())
    m.Add(x[0] == 1)                                              # vertex-transitive: wlog 0 in S
    m.Maximize(sum(x)); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(m); return int(s.ObjectiveValue()), int(s.BestObjectiveBound()), st == cp_model.OPTIMAL
d = int(sys.argv[1]); tl = float(sys.argv[2]) if len(sys.argv) > 2 else 120
lo = construction(d); ub = (d - 1) * (1 << d) // (2 * d)
print(f"Q_{d}: construction (verified) {lo}; Cayley upper bound {ub}", flush=True)
if d <= 8:
    v, b, opt = exact(d, tl); print(f"Q_{d}: CP-SAT best {v}, solver bound {b}, {'OPTIMAL' if opt else 'not closed'}")
