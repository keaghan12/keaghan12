"""Square grid Z^2: independent sets S such that every vertex outside S has a number of
neighbours in S lying in ALLOWED.  odd independence (arXiv:2510.01897): ALLOWED={0,1,3},
known 3/8 <= density <= 5/13.  Problem 29 there: ALLOWED={0,1,2,3}.
usage: grid_odd.py h w [odd|p29]"""
import sys, numpy as np
from mlp import *
def patterns(h, w, allowed):
    P = indep_patterns(h, w); ok = np.ones(len(P), bool)
    for r in range(1, h - 1):
        for c in range(1, w - 1):
            n = bit(P, w, r - 1, c) + bit(P, w, r + 1, c) + bit(P, w, r, c - 1) + bit(P, w, r, c + 1)
            ok &= (bit(P, w, r, c) == 1) | np.isin(n, allowed)
    P = P[ok]; cnt = sum(bit(P, w, r, c) for r in range(h) for c in range(w))
    return P, cnt
if __name__ == "__main__":
    h, w = int(sys.argv[1]), int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else "odd"
    P, cnt = patterns(h, w, [0, 1, 3] if mode == "odd" else [0, 1, 2, 3])
    val, res, _, _ = solve(P, cnt / (h * w), h, w)
    print(f"{mode} window {h}x{w}: {len(P)} patterns, LP bound = {val:.6f}", flush=True)
