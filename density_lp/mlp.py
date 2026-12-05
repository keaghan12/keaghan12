"""Generic shift-invariant marginal LP.  P: int64 array of locally valid h x w window
patterns (bit r*w+c), score: per-pattern objective (already normalised per cell)."""
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
def sub(P, w, rows, cols):
    out = np.zeros_like(P); i = 0
    for r in rows:
        for c in cols:
            out |= ((P >> (r * w + c)) & 1) << i; i += 1
    return out
def build(P, h, w):
    N = len(P); rows_, cols_, vals_, keysl, idx = [], [], [], [], []; nrow = 0
    for A, B in ((sub(P, w, range(h), range(w - 1)), sub(P, w, range(h), range(1, w))),
                 (sub(P, w, range(h - 1), range(w)), sub(P, w, range(1, h), range(w)))):
        keys = np.unique(np.concatenate([A, B])); ia = np.searchsorted(keys, A); ib = np.searchsorted(keys, B)
        rows_ += [ia + nrow, ib + nrow]; cols_ += [np.arange(N)] * 2; vals_ += [np.ones(N), -np.ones(N)]
        keysl.append(keys); idx.append((ia, ib, nrow)); nrow += len(keys)
    rows_.append(np.full(N, nrow)); cols_.append(np.arange(N)); vals_.append(np.ones(N)); nrow += 1
    A = sp.csr_matrix((np.concatenate(vals_), (np.concatenate(rows_), np.concatenate(cols_))), shape=(nrow, N))
    return A, keysl, idx
def solve(P, score, h, w, method="highs"):
    A, keysl, idx = build(P, h, w); b = np.zeros(A.shape[0]); b[-1] = 1
    res = linprog(-np.asarray(score, float), A_eq=A, b_eq=b, bounds=(0, None), method=method)
    return -res.fun, res, keysl, idx
def bit(P, w, r, c): return (P >> (r * w + c)) & 1
def indep_patterns(h, w, torus_w=False):
    """all independent sets of the h x w grid graph as bitmasks"""
    rows = np.array([m for m in range(1 << w) if m & (m >> 1) == 0], dtype=np.int64)
    P = rows.copy()
    for r in range(1, h):
        last = (P >> ((r - 1) * w)) & ((1 << w) - 1)
        ok = (last[:, None] & rows[None, :]) == 0
        i, j = np.nonzero(ok); P = P[i] | (rows[j] << (r * w))
    return P
def certify(P, cnt, h, w, out, meta, norm=None, denoms=(1, 2, 4, 8, 12, 24, 60, 120, 720, 5040, 10**4, 10**5, 10**6, 10**8)):
    """solve, round dual potentials to rationals, compute the exact bound they prove, save."""
    import json
    from fractions import Fraction
    from math import lcm
    norm = norm or h * w
    val, res, keysl, idx = solve(P, cnt / norm, h, w, method="highs-ds")
    y = res.eqlin.marginals; best = None
    for D in denoms:
        yr = [Fraction(float(v)).limit_denominator(D) for v in y[:-1]]
        L = norm
        for f in yr: L = lcm(L, f.denominator)
        yi = np.array([int(f * L) for f in yr], dtype=object)
        tot = cnt.astype(object) * (L // norm)
        for (ia, ib, off) in idx: tot = tot + yi[ia + off] - yi[ib + off]
        bound = Fraction(int(max(tot)), L)
        if best is None or bound < best[0]: best = (bound, L, yi)
        if abs(float(bound) - val) < 1e-12: break
    bound, L, yi = best
    cert = dict(meta); cert.update({"h": h, "w": w, "norm": norm, "den": L, "bound": [bound.numerator, bound.denominator],
        "F": {str(int(key)): int(yi[i + idx[0][2]]) for i, key in enumerate(keysl[0]) if yi[i + idx[0][2]] != 0},
        "G": {str(int(key)): int(yi[i + idx[1][2]]) for i, key in enumerate(keysl[1]) if yi[i + idx[1][2]] != 0}})
    json.dump(cert, open(out, "w"), separators=(",", ":"))
    print(f"LP value {val:.9f}; certificate proves <= {bound} (den {L}); wrote {out}", flush=True)
    return cert
def certify_l1(P, cnt, h, w, out, meta, target, norm=None, denoms=(1, 2, 3, 4, 6, 8, 12, 24, 48, 60, 120, 240, 720, 5040, 10**4, 10**5, 10**6)):
    """Like certify, but solves the dual directly with the bound fixed at the rational `target`
    and minimal L1 norm of the potentials (gives a sparse vertex with small denominators)."""
    import json
    from fractions import Fraction
    from math import lcm
    norm = norm or h * w
    A, keysl, idx = build(P, h, w); m = A.shape[0] - 1; At = A[:m].T.tocsr()      # patterns x potentials
    ub = float(target) - cnt / norm
    res = linprog(np.ones(2 * m), A_ub=sp.hstack([At, -At]).tocsr(), b_ub=ub, bounds=(0, None), method="highs-ds")
    if res.status != 0: print("dual infeasible at target", target, res.message); return None
    y = res.x[:m] - res.x[m:]; best = None
    for D in denoms:
        yr = [Fraction(float(v)).limit_denominator(D) for v in y]
        L = norm
        for f in yr: L = lcm(L, f.denominator)
        yi = np.array([int(f * L) for f in yr], dtype=object)
        tot = cnt.astype(object) * (L // norm)
        for (ia, ib, off) in idx: tot = tot + yi[ia + off] - yi[ib + off]
        bound = Fraction(int(max(tot)), L)
        if best is None or bound < best[0]: best = (bound, L, yi)
        if bound <= target: break
    bound, L, yi = best
    cert = dict(meta); cert.update({"h": h, "w": w, "norm": norm, "den": L, "bound": [bound.numerator, bound.denominator],
        "F": {str(int(key)): int(yi[i + idx[0][2]]) for i, key in enumerate(keysl[0]) if yi[i + idx[0][2]] != 0},
        "G": {str(int(key)): int(yi[i + idx[1][2]]) for i, key in enumerate(keysl[1]) if yi[i + idx[1][2]] != 0}})
    json.dump(cert, open(out, "w"), separators=(",", ":"))
    print(f"certificate proves <= {bound} (den {L}, {len(cert['F'])}+{len(cert['G'])} nonzero potentials); wrote {out}", flush=True)
    return cert
