"""Corner / edge patches of a large knight board.  Cells [0,m) x [0,w); the board is assumed to extend
beyond row m-1 (and beyond column w-1 unless w is the full width).  Proper everywhere; odd condition at each
cell all of whose on-board neighbours lie inside the patch.   usage: corner.py k mmax [tl]"""
import sys
from ortools.sat.python import cp_model
MOVES = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
def corner(m_, k, tl=120, sides=2):
    # sides=2: board edges at row 0 and column 0 (a corner); sides=1: only row 0 is an edge
    m = cp_model.CpModel(); V = [(a, b) for a in range(m_) for b in range(m_)]
    x = {(v, c): m.NewBoolVar("") for v in V for c in range(k)}
    for v in V: m.AddExactlyOne(x[v, c] for c in range(k))
    for (a, b) in V:
        onboard = [(a + da, b + db) for da, db in MOVES if a + da >= 0 and (sides == 1 or b + db >= 0)]
        N = [u for u in onboard if u in x or (u, 0) in x]
        N = [u for u in onboard if 0 <= u[0] < m_ and 0 <= u[1] < m_]
        for c in range(k):
            for u in N: m.AddBoolOr([x[(a, b), c].Not(), x[u, c].Not()])
            if len(N) == len(onboard) and len(N) >= 2:
                t = m.NewIntVar(0, 4, ""); z = m.NewBoolVar("")
                m.Add(sum(x[u, c] for u in N) == 2 * t - z); m.Add(t == 0).OnlyEnforceIf(z.Not())
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    return s.StatusName(s.Solve(m))
if __name__ == "__main__":
    k, mmax = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 120
    for sides in (2, 1):
        for m_ in range(4, mmax + 1):
            r = corner(m_, k, tl, sides); print("sides", sides, "m", m_, "k", k, r, flush=True)
            if r != "OPTIMAL": break
