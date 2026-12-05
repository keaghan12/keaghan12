"""Independent exact checker (pure Python integers, no numpy / LP code shared).
usage: check_cert.py cert.json
Enumerates every 0/1 filling of the h x w window; skips those in which some king has more
than k king-neighbours inside the window (such fillings cannot occur in a k-dependent set);
for the rest verifies   den*kings + h*w*(F[left]-F[right]+G[top]-G[bottom]) <= den*h*w*bound.
Summing this inequality over all positions of the window on an N x N torus, the F and G terms
telescope to zero, so (number of kings)/N^2 <= bound; non-toroidal boards differ by O(N)."""
import sys, json
c = json.load(open(sys.argv[1])); k, h, w, den = c["k"], c["h"], c["w"], c["den"]
bn, bd = c["bound"]; F = {int(a): b for a, b in c["F"].items()}; G = {int(a): b for a, b in c["G"].items()}
cells = [(r, q) for r in range(h) for q in range(w)]
nbmask = []
for (r, q) in cells:
    m = 0
    for (r2, q2) in cells:
        if (r2, q2) != (r, q) and abs(r2 - r) <= 1 and abs(q2 - q) <= 1: m |= 1 << (r2 * w + q2)
    nbmask.append(m)
def extract(p, rows, cols):
    o = 0; i = 0
    for r in rows:
        for q in cols:
            o |= ((p >> (r * w + q)) & 1) << i; i += 1
    return o
# lookup tables per row to make extraction fast
colL = [extract(x, [0], range(w - 1)) for x in range(1 << w)] if False else None
rowmask = (1 << w) - 1
Lrow = [x & ((1 << (w - 1)) - 1) for x in range(1 << w)]; Rrow = [x >> 1 for x in range(1 << w)]
worst = None; nvalid = 0; tight = 0
for p in range(1 << (h * w)):
    ok = True; x = p; i = 0
    while x:
        if x & 1 and bin(p & nbmask[i]).count("1") > k: ok = False; break
        x >>= 1; i += 1
    if not ok: continue
    nvalid += 1
    left = right = 0
    for r in range(h):
        row = (p >> (r * w)) & rowmask
        left |= Lrow[row] << (r * (w - 1)); right |= Rrow[row] << (r * (w - 1))
    top = p & ((1 << ((h - 1) * w)) - 1); bot = p >> w
    val = den * bin(p).count("1") + h * w * (F.get(left, 0) - F.get(right, 0) + G.get(top, 0) - G.get(bot, 0))
    if worst is None or val > worst: worst = val
    if val * bd == den * h * w * bn: tight += 1
    assert val * bd <= den * h * w * bn, ("VIOLATION", p)
print(f"k={k} window {h}x{w}: {nvalid} valid fillings checked, {tight} tight; density <= {bn}/{bd} VERIFIED")
