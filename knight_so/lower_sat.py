"""Independent check (pure SAT, different solver from patch.py) that no 3-colouring of an a x b patch of
the infinite knight board is proper and satisfies the odd condition at the interior cells (those with
all 8 neighbours in the patch).  Hence chi_so(infinite knight graph) >= 4, and chi_so >= 4 for every
finite board containing the patch.   usage: lower_sat.py a b [k] [cnf-out]"""
import sys, itertools
from pysat.solvers import Cadical153
MOVES = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def cnf(a_, b_, k):
    var = {}; cl = []
    def X(v, c): return var.setdefault((v, c), len(var) + 1)
    V = [(a, b) for a in range(a_) for b in range(b_)]
    for v in V:
        cl.append([X(v, c) for c in range(k)])
        for c, d in itertools.combinations(range(k), 2): cl.append([-X(v, c), -X(v, d)])
    for (a, b) in V:
        N = [(a + da, b + db) for da, db in MOVES if 0 <= a + da < a_ and 0 <= b + db < b_]
        for c in range(k):
            for u in N:
                if u > (a, b): cl.append([-X((a, b), c), -X(u, c)])
            if len(N) == 8:
                # forbid every assignment of the 8 neighbour indicators with an even nonzero count
                for bits in itertools.product((0, 1), repeat=8):
                    if sum(bits) % 2 == 0 and sum(bits) > 0:
                        cl.append([(-X(u, c) if bt else X(u, c)) for u, bt in zip(N, bits)])
    return len(var), cl
if __name__ == "__main__":
    a_, b_ = int(sys.argv[1]), int(sys.argv[2]); k = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    n, cl = cnf(a_, b_, k)
    if len(sys.argv) > 4:
        with open(sys.argv[4], "w") as f:
            f.write(f"p cnf {n} {len(cl)}\n"); f.writelines(" ".join(map(str, c)) + " 0\n" for c in cl)
    s = Cadical153(bootstrap_with=cl); r = s.solve()
    print(f"{a_}x{b_} patch, {k} colours: {n} variables, {len(cl)} clauses ->", "SAT" if r else "UNSAT")
