"""Which grids P_n x P_k have a strong odd 4-colouring?  (f(n,k) = chi_so is 4 or 5 for n,k >= 4, Theorem 15
of arXiv:2510.01897.)  Pure SAT from the definition.   usage: grid4.py N [k]"""
import sys, itertools
from pysat.solvers import Cadical153
def colouring(n, m, k=4):
    var = {}; cl = []
    X = lambda v, c: var.setdefault((v, c), len(var) + 1)
    V = [(a, b) for a in range(n) for b in range(m)]
    for v in V:
        cl.append([X(v, c) for c in range(k)])
        for c, d in itertools.combinations(range(k), 2): cl.append([-X(v, c), -X(v, d)])
    for (a, b) in V:
        N = [(a + da, b + db) for da, db in ((1,0),(-1,0),(0,1),(0,-1)) if 0 <= a + da < n and 0 <= b + db < m]
        for c in range(k):
            for u in N: cl.append([-X((a, b), c), -X(u, c)])
            for bits in itertools.product((0, 1), repeat=len(N)):
                if sum(bits) % 2 == 0 and sum(bits) > 0:
                    cl.append([(-X(u, c) if bt else X(u, c)) for u, bt in zip(N, bits)])
    cl += [[X((0, 0), 0)], [X((0, 1), 1)]] if m > 1 else []
    s = Cadical153(bootstrap_with=cl)
    if not s.solve(): return None
    mod = set(l for l in s.get_model() if l > 0)
    return [[next(c for c in range(k) if X((a, b), c) in mod) for b in range(m)] for a in range(n)]
if __name__ == "__main__":
    N = int(sys.argv[1]); k = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    print("    " + " ".join(f"{m:2d}" for m in range(2, N + 1)))
    for n in range(2, N + 1):
        print(f"{n:2d}: " + " ".join((" ." if m < n else (" Y" if colouring(n, m, k) else " -")) for m in range(2, N + 1)), flush=True)
