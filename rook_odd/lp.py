"""Window-LP upper bound for the odd independence density of the infinite r-Rook graph.
usage: lp.py r h w"""
import sys, numpy as np
sys.path.insert(0, "../density_lp")
from mlp import solve, bit
def patterns(r, h, w):
    rows = [m for m in range(1 << w) if all(not ((m >> i) & 1 and (m >> j) & 1) for i in range(w) for j in range(i + 1, min(w, i + r + 1)))]
    rows = np.array(rows, dtype=np.int64); P = rows.copy(); mask = (1 << w) - 1
    for y in range(1, h):
        ok = np.ones((len(P), len(rows)), bool)
        for k in range(1, min(r, y) + 1):
            prev = (P >> ((y - k) * w)) & mask
            ok &= (prev[:, None] & rows[None, :]) == 0
        i, j = np.nonzero(ok); P = P[i] | (rows[j] << (y * w))
    good = np.ones(len(P), bool)
    for y in range(r, h - r):
        for x in range(r, w - r):
            n = sum(bit(P, w, y + s * k, x) + bit(P, w, y, x + s * k) for k in range(1, r + 1) for s in (1, -1))
            good &= (bit(P, w, y, x) == 1) | np.isin(n, [0, 1, 3])
    P = P[good]; cnt = sum(bit(P, w, y, x) for y in range(h) for x in range(w))
    return P, cnt
if __name__ == "__main__":
    r, h, w = map(int, sys.argv[1:4]); P, cnt = patterns(r, h, w)
    val = solve(P, cnt / (h * w), h, w)[0]
    print(f"r={r} window {h}x{w}: {len(P)} patterns, LP bound {val:.6f}   (1/(2r+1)={1/(2*r+1):.6f}, 3/(4r+3)={3/(4*r+3):.6f})", flush=True)
