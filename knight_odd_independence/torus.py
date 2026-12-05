"""Odd independent sets in the knight graph (Caro, Petrusevski, Skrekovski, Tuza,
"The odd independence number of graphs, II", arXiv:2510.01897).

S is odd independent if S is independent and every vertex outside S has either no
neighbour in S or an odd number of neighbours in S.  The paper (as reported) gives
    (7/16) n^2 - O(n) <= alpha_od(Knight_n) <= (7/15) n^2 + O(n).
We maximise |S| on a p x q torus (p, q >= 5 so that the 8 knight neighbours are distinct);
a periodic pattern of density d gives alpha_od >= d n^2 - O(n) ... provided the pattern
also behaves on the boundary, so torus results are evidence / candidates, to be
followed by a finite-board check (see finite.py).
usage: torus.py p q [time_limit] [workers]
"""
import sys
from ortools.sat.python import cp_model
MOVES = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
def solve(p, q, tl=120, workers=4):
    m = cp_model.CpModel()
    x = [[m.NewBoolVar("") for _ in range(q)] for _ in range(p)]
    for r in range(p):
        for c in range(q):
            cnt = sum(x[(r + a) % p][(c + b) % q] for a, b in MOVES)
            a_ = m.NewIntVar(0, 3, ""); b_ = m.NewBoolVar("")
            m.Add(cnt == 2 * a_ + b_); m.Add(a_ <= 3 * b_)      # cnt in {0,1,3,5,7}
            m.Add(cnt == 0).OnlyEnforceIf(x[r][c])               # independence
    m.Add(x[0][0] == 1)
    m.Maximize(sum(map(sum, x)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    st = s.Solve(m)
    X = [[s.Value(x[r][c]) for c in range(q)] for r in range(p)]
    return s.StatusName(st), sum(map(sum, X)), s.BestObjectiveBound(), X
def check(X):
    p, q = len(X), len(X[0])
    for r in range(p):
        for c in range(q):
            k = sum(X[(r + a) % p][(c + b) % q] for a, b in MOVES)
            assert (k == 0) if X[r][c] else (k == 0 or k % 2 == 1), (r, c, k)
    return sum(map(sum, X))
if __name__ == "__main__":
    p, q = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 120
    w = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    st, val, bound, X = solve(p, q, tl, w); check(X)
    print(f"{p}x{q} torus: {st} |S|={val} (bound {bound:.0f}) density={val/(p*q):.4f}  7/16={7*p*q/16:.2f} 7/15={7*p*q/15:.2f}", flush=True)
    if 16 * val > 7 * p * q: print("DENSITY > 7/16")
    print("\n".join("".join("S" if v else "." for v in row) for row in X))
