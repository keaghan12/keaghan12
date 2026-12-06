"""4-colourings of knight boards that can be stretched.

A strong odd colouring T of the a x b board is *stretchable at (r, s)* if rows r-2..r+1 coincide with rows
r+6..r+9 and columns s-2..s+1 coincide with columns s+6..s+9.  Then repeating rows r..r+7 (and columns
s..s+7) any number of times gives a strong odd colouring of the (a+8i) x (b+8j) board, because every cell of
the big board sees exactly the same 5 x 5 surroundings (and the same distance to the board edge) as some
cell of T.   usage: template.py a b [k]  ->  prints a template or UNSAT"""
import sys, itertools, json
from pysat.solvers import Cadical153
MOVES = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def canon(i, r):
    return i - 8 if r is not None and r + 6 <= i <= r + 9 else i
def solve(a_, b_, k=4, r=None, s=None):
    var = {}; cl = []
    def X(v, c):
        v = (canon(v[0], r), canon(v[1], s)); return var.setdefault((v, c), len(var) + 1)
    V = [(a, b) for a in range(a_) for b in range(b_)]
    for v in V:
        cl.append([X(v, c) for c in range(k)])
        for c, d in itertools.combinations(range(k), 2): cl.append([-X(v, c), -X(v, d)])
    for (a, b) in V:
        N = [(a + da, b + db) for da, db in MOVES if 0 <= a + da < a_ and 0 <= b + db < b_]
        for c in range(k):
            for u in N: cl.append([-X((a, b), c), -X(u, c)])
            for bits in itertools.product((0, 1), repeat=len(N)):
                if sum(bits) % 2 == 0 and sum(bits) > 0:
                    cl.append([(-X(u, c) if bt else X(u, c)) for u, bt in zip(N, bits)])
    sol = Cadical153(bootstrap_with=cl)
    if not sol.solve(): return None
    m = set(l for l in sol.get_model() if l > 0)
    return [[next(c for c in range(k) if X((a, b), c) in m) for b in range(b_)] for a in range(a_)]
if __name__ == "__main__":
    a_, b_ = int(sys.argv[1]), int(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == "plain": T = solve(a_, b_)
    else: T = solve(a_, b_, 4, (a_ - 8) // 2, (b_ - 8) // 2)
    print(a_, b_, "UNSAT" if T is None else "OK", flush=True)
    if T: [print(" ".join(map(str, row))) for row in T]
