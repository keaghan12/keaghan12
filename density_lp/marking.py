"""OEIS A362016: mark cells; score = density of unmarked cells with >= 3 marked king-neighbours.
r = limsup a(n)/n^2; OEIS: 2/3 <= r < 8/11.   usage: marking.py h w"""
import sys, numpy as np
from mlp import *
def patterns(h, w):
    P = np.arange(1 << (h * w), dtype=np.int64); good = np.zeros(len(P), np.int64)
    for r in range(1, h - 1):
        for c in range(1, w - 1):
            n = sum(bit(P, w, r + a, c + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)
            good += (bit(P, w, r, c) == 0) & (n >= 3)
    return P, good
if __name__ == "__main__":
    h, w = int(sys.argv[1]), int(sys.argv[2]); P, good = patterns(h, w)
    val, res, _, _ = solve(P, good / ((h - 2) * (w - 2)), h, w)
    print(f"marking window {h}x{w}: {len(P)} patterns, LP bound = {val:.6f}  (8/11={8/11:.6f}, 53/77={53/77:.6f})", flush=True)
