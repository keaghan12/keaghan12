"""Exact alpha_od of the knight graph on the p x q board for ALL q, by a column transfer (max-plus) recursion.

State after j columns: the contents of the last 4 columns.  When column j+1 is appended, independence is
checked against columns j, j-1, and the odd condition is checked for the cells of column j-1 (whose
neighbours lie in columns j-3..j+1, all known).  The answer for q columns is read off after appending two
empty virtual columns (whose own cells are not checked).
Proof for all q: v_{q+1} = v_q (x) M in max-plus algebra.  `certificate` finds (q0, c, L) and verifies
(U) support(v_{q0+c}) within support(v_{q0}) and v_{q0+c} <= v_{q0} + L entrywise;
(D) with D = states where (U) is an equality and x = v_{q0} restricted to D: (x (x) M^c) >= x + L on D;
(B) for t < c the best completed value from x (x) M^t equals alpha(q0 + t).
These give alpha(q0 + t + m c) = alpha(q0 + t) + m L for all m >= 0 (see README).   usage: dp.py p [qmax]"""
import sys
def run(p, Q):
    full = range(1 << p)
    def att(mask_from, d):  # cells of a column at horizontal distance d attacked from mask_from
        s = 3 - d           # vertical shift: d=1 -> 2, d=2 -> 1
        return ((mask_from << s) | (mask_from >> s)) & ((1 << p) - 1)
    def ok_new(c3, c2, new):      # independence of the new column with the two before it
        return not (att(new, 1) & c3) and not (att(new, 2) & c2)
    def cnt(a, r, cols):          # number of chosen neighbours of cell (row r) ; cols = [(mask, d)]
        n = 0
        for mask, d in cols:
            s = 3 - d
            for rr in (r - s, r + s):
                if 0 <= rr < p and mask >> rr & 1: n += 1
        return n
    def col_ok(c0, c1, c2, c3, new):   # odd condition for the cells of column c2 (neighbours: c0,c1 at d=2,1; c3,new at d=1,2)
        for r in range(p):
            if c2 >> r & 1: continue
            n = cnt(0, r, [(c0, 2), (c1, 1), (c3, 1), (new, 2)])
            if n and n % 2 == 0: return False
        return True
    pop = [bin(m).count("1") for m in full]
    def step(v, choices, real):
        w = {}
        for (c0, c1, c2, c3), val in v.items():
            for new in choices:
                if not ok_new(c3, c2, new): continue
                if real and not col_ok(c0, c1, c2, c3, new): continue   # real: the checked column (two before the new one) exists
                key = (c1, c2, c3, new); nv = val + pop[new]
                if w.get(key, -1) < nv: w[key] = nv
        return w
    def answer(v, q):                                  # virtual columns q+1, q+2 check columns q-1, q
        return max(step(step(v, [0], q >= 2), [0], True).values())
    v = {(0, 0, 0, 0): 0}; vals = []; hist = []
    for q in range(1, Q + 1):
        v = step(v, full, q >= 3)                      # appending column q checks column q-2
        vals.append(answer(v, q)); hist.append(v)
    return vals, hist, step, answer, full
def certificate(p, Q):
    """Find (q0, c, L) and verify the three conditions (U), (D), (B) of the README; they prove
    alpha(q + c) = alpha(q) + L for all q >= q0."""
    vals, hist, step, answer, full = run(p, Q)
    for c in range(1, Q // 3):
        for q0 in range(3, Q - c + 1):
            x, y = hist[q0 - 1], hist[q0 + c - 1]
            L = vals[q0 + c - 1] - vals[q0 - 1]
            if not all(k in x and y[k] <= x[k] + L for k in y): continue            # (U)
            D = {k: x[k] for k in y if y[k] == x[k] + L}
            a = dict(D); ok = True
            for t in range(c):                                                       # (B)
                if answer(a, q0 + t) != vals[q0 + t - 1]: ok = False; break
                a = step(a, full, True)
            if ok and all(a.get(k, -1) >= D[k] + L for k in D):                      # (D)
                return vals, (q0, c, L, len(D), len(x))
    return vals, None
if __name__ == "__main__":
    p = int(sys.argv[1]); Q = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    vals, cert = certificate(p, Q)
    print("p =", p, "alpha_od for q = 1..%d:" % min(Q, 80), " ".join(map(str, vals[:80])))
    print("certificate (q0, period c, increment L, |D|, states):", cert)
    if cert:
        q0, c, L = cert[:3]
        print("=> alpha(q + %d) = alpha(q) + %d for all q >= %d;  values for q = %d..%d:" % (c, L, q0, q0, q0 + c - 1), vals[q0 - 1:q0 + c - 1])
