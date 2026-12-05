"""Upper bounds on the limiting density of k-dependent king sets (each king attacks at
most k others) via the shift-invariant marginal LP on an h x w window.

Any configuration on the infinite board (or a torus) induces a translation-invariant
distribution mu on h x w patterns.  mu is supported on locally valid patterns and its
(h x (w-1)) and ((h-1) x w) marginals agree under the two shifts.  Maximising the expected
king density over all such mu therefore upper-bounds the true limiting density tau_k.
(Ionascu-Pritikin-Wright, arXiv:math/0608140, conjecture tau_4 = 3/5 and tau_5 = 9/13,
 and prove tau_4 <= 0.608956, tau_5 <= 0.693943.)
usage: marginal_lp.py k h w
"""
import sys, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
def valid_patterns(k, h, w):
    n = h * w; P = np.arange(1 << n, dtype=np.int64)
    bit = lambda r, c: (P >> (r * w + c)) & 1
    ok = np.ones(1 << n, dtype=bool); cnt = np.zeros(1 << n, dtype=np.int64)
    for r in range(h):
        for c in range(w):
            x = bit(r, c); cnt += x
            nb = sum(bit(r + a, c + b) for a in (-1, 0, 1) for b in (-1, 0, 1)
                     if (a or b) and 0 <= r + a < h and 0 <= c + b < w)
            ok &= ~((x == 1) & (nb > k))
    return P[ok], cnt[ok]
def sub(P, h, w, rows, cols):
    out = np.zeros_like(P); i = 0
    for r in rows:
        for c in cols:
            out |= ((P >> (r * w + c)) & 1) << i; i += 1
    return out
def solve(k, h, w):
    P, cnt = valid_patterns(k, h, w); N = len(P)
    rows_, cols_, vals_ = [], [], []; nrow = 0
    for (A, B) in ((sub(P, h, w, range(h), range(w - 1)), sub(P, h, w, range(h), range(1, w))),
                   (sub(P, h, w, range(h - 1), range(w)), sub(P, h, w, range(1, h), range(w)))):
        keys = np.unique(np.concatenate([A, B])); ia = np.searchsorted(keys, A); ib = np.searchsorted(keys, B)
        rows_ += [ia + nrow, ib + nrow]; cols_ += [np.arange(N), np.arange(N)]; vals_ += [np.ones(N), -np.ones(N)]
        nrow += len(keys)
    rows_.append(np.full(N, nrow)); cols_.append(np.arange(N)); vals_.append(np.ones(N)); nrow += 1
    A = sp.csr_matrix((np.concatenate(vals_), (np.concatenate(rows_), np.concatenate(cols_))), shape=(nrow, N))
    b = np.zeros(nrow); b[-1] = 1
    res = linprog(-cnt / (h * w), A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return -res.fun, N, nrow, res
if __name__ == "__main__":
    k, h, w = map(int, sys.argv[1:4])
    val, N, m, _ = solve(k, h, w)
    print(f"k={k} window {h}x{w}: {N} patterns, {m} constraints, LP bound = {val:.6f}", flush=True)
