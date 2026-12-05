"""Solve the marginal LP (see marginal_lp.py), round the dual potentials to rationals and
write them as a certificate.  usage: make_cert.py k h w out.json
The certificate is two integer-valued potentials (over a common denominator):
  F on h x (w-1) patterns, G on (h-1) x w patterns.
Claim checked by check_cert.py: for every locally valid h x w pattern P
  kings(P)/(h w) + F(left part) - F(right part) + G(top part) - G(bottom part) <= bound."""
import sys, json, numpy as np, scipy.sparse as sp
from fractions import Fraction
from math import lcm
from scipy.optimize import linprog
from marginal_lp import valid_patterns, sub
k, h, w = map(int, sys.argv[1:4]); out = sys.argv[4]
P, cnt = valid_patterns(k, h, w); N = len(P)
parts = [(sub(P, h, w, range(h), range(w - 1)), sub(P, h, w, range(h), range(1, w))),
         (sub(P, h, w, range(h - 1), range(w)), sub(P, h, w, range(1, h), range(w)))]
rows_, cols_, vals_, keysl, idx = [], [], [], [], []; nrow = 0
for A, B in parts:
    keys = np.unique(np.concatenate([A, B])); ia = np.searchsorted(keys, A); ib = np.searchsorted(keys, B)
    rows_ += [ia + nrow, ib + nrow]; cols_ += [np.arange(N)] * 2; vals_ += [np.ones(N), -np.ones(N)]
    keysl.append(keys); idx.append((ia, ib, nrow)); nrow += len(keys)
rows_.append(np.full(N, nrow)); cols_.append(np.arange(N)); vals_.append(np.ones(N)); nrow += 1
A = sp.csr_matrix((np.concatenate(vals_), (np.concatenate(rows_), np.concatenate(cols_))), shape=(nrow, N))
b = np.zeros(nrow); b[-1] = 1
res = linprog(-cnt / (h * w), A_eq=A, b_eq=b, bounds=(0, None), method="highs-ds")
y = res.eqlin.marginals; print("LP value", -res.fun, flush=True)
best = None
for D in (60, 120, 240, 360, 720, 1440, 5040, 10**4, 10**5, 10**6, 10**8):
    yr = [Fraction(float(v)).limit_denominator(D) for v in y[:-1]]
    L = 1
    for f in yr: L = lcm(L, f.denominator)
    L = lcm(L, h * w)
    yi = np.array([int(f * L) for f in yr], dtype=object)
    tot = cnt.astype(object) * (L // (h * w))
    for (ia, ib, off) in idx: tot = tot + yi[ia + off] - yi[ib + off]
    bound = Fraction(int(max(tot)), L)
    print("max denominator", D, "common den", L if L < 10**12 else "huge", "exact bound", bound, float(bound), flush=True)
    if best is None or bound < best[0]: best = (bound, L, yi)
    if abs(float(bound) + res.fun) < 1e-12: break
bound, L, yi = best
cert = {"k": k, "h": h, "w": w, "den": L, "bound": [bound.numerator, bound.denominator],
        "F": {str(int(key)): int(yi[i + idx[0][2]]) for i, key in enumerate(keysl[0]) if yi[i + idx[0][2]] != 0},
        "G": {str(int(key)): int(yi[i + idx[1][2]]) for i, key in enumerate(keysl[1]) if yi[i + idx[1][2]] != 0}}
json.dump(cert, open(out, "w"), separators=(",", ":")); print("wrote", out, "bound", bound)
