"""Z^3 grid, odd independent sets (independent; every outside vertex has 0 or an odd number
of neighbours in the set).  Known now: density >= 5/12 (odd_grid_highdim/construct.py) and
<= 5/11 (counting).  Marginal LP over a x b x c windows.   usage: grid3d.py a b c"""
import sys, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
def run(a, b, c, allowed=(0, 1, 3, 5)):
    idx = lambda x, y, z: (x * b + y) * c + z
    n2 = b * c
    lay = [m for m in range(1 << n2) if all(not ((m >> (y * c + z)) & 1 and ((z + 1 < c and (m >> (y * c + z + 1)) & 1) or (y + 1 < b and (m >> ((y + 1) * c + z)) & 1))) for y in range(b) for z in range(c))]
    lay = np.array(lay, dtype=np.int64); P = lay.copy()
    for x in range(1, a):
        last = (P >> ((x - 1) * n2)) & ((1 << n2) - 1)
        i, j = np.nonzero((last[:, None] & lay[None, :]) == 0); P = P[i] | (lay[j] << (x * n2))
    bit = lambda x, y, z: (P >> idx(x, y, z)) & 1
    ok = np.ones(len(P), bool)
    for x in range(1, a - 1):
        for y in range(1, b - 1):
            for z in range(1, c - 1):
                n = bit(x-1,y,z)+bit(x+1,y,z)+bit(x,y-1,z)+bit(x,y+1,z)+bit(x,y,z-1)+bit(x,y,z+1)
                ok &= (bit(x, y, z) == 1) | np.isin(n, allowed)
    P = P[ok]; bit = lambda x, y, z: (P >> idx(x, y, z)) & 1
    N = len(P); cnt = sum(bit(x, y, z) for x in range(a) for y in range(b) for z in range(c))
    def sub(xs, ys, zs):
        o = np.zeros_like(P); i = 0
        for x in xs:
            for y in ys:
                for z in zs: o |= bit(x, y, z) << i; i += 1
        return o
    R = lambda n: range(n)
    pairs = [(sub(range(a-1), R(b), R(c)), sub(range(1, a), R(b), R(c))),
             (sub(R(a), range(b-1), R(c)), sub(R(a), range(1, b), R(c))),
             (sub(R(a), R(b), range(c-1)), sub(R(a), R(b), range(1, c)))]
    rows, cols, vals = [], [], []; nrow = 0
    for A, B in pairs:
        keys = np.unique(np.concatenate([A, B]))
        rows += [np.searchsorted(keys, A) + nrow, np.searchsorted(keys, B) + nrow]; cols += [np.arange(N)] * 2
        vals += [np.ones(N), -np.ones(N)]; nrow += len(keys)
    rows.append(np.full(N, nrow)); cols.append(np.arange(N)); vals.append(np.ones(N)); nrow += 1
    M = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nrow, N))
    rhs = np.zeros(nrow); rhs[-1] = 1
    res = linprog(-cnt / (a * b * c), A_eq=M, b_eq=rhs, bounds=(0, None), method="highs")
    print(f"3D window {a}x{b}x{c}: {N} patterns, {nrow} constraints, LP bound = {-res.fun:.6f} (5/12={5/12:.6f}, 5/11={5/11:.6f})", flush=True)
if __name__ == "__main__": run(*map(int, sys.argv[1:4]))
