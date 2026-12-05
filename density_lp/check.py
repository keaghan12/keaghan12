"""Independent exact checker for window certificates (pure Python integers; shares no code
with the LP side).   usage: check.py cert.json

A certificate holds a window size h x w, integer tables F (on h x (w-1) patterns) and
G (on (h-1) x w patterns), a denominator den and a claimed bound b.  The checker enumerates
ALL 0/1 fillings of the window, discards those that visibly break the rule of the problem
(such a filling can never appear as a window of a legal configuration), and for the others
checks
      den*score(P) + norm*( F[left] - F[right] + G[top] - G[bottom] )  <=  den*norm*b   (norm = h*w),
where score(P) = number of 1-cells of P (for 'marking': the number of interior cells that are
unmarked and have >= 3 marked king-neighbours, and h*w is replaced by (h-2)*(w-2)), left/right = P without its last/first column,
top/bottom = P without its last/first row.  Summing over every position of the window in an
N x N board the F and G terms telescope down to O(N) boundary terms, so every legal
configuration has at most b*N^2 + O(N) ones: the limiting density is at most b."""
import sys, json
c = json.load(open(sys.argv[1])); h, w, den = c["h"], c["w"], c["den"]; prob = c["problem"]; norm = c.get("norm", h * w)
assert den > 0 and (prob == "marking" or norm == h * w), "bad den/norm"
bn, bd = c["bound"]; F = {int(a): b for a, b in c["F"].items()}; G = {int(a): b for a, b in c["G"].items()}
def cell(p, r, q): return (p >> (r * w + q)) & 1 if 0 <= r < h and 0 <= q < w else 0
def inside(r, q): return 0 <= r < h and 0 <= q < w
K8 = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]; R4 = [(0, 1), (0, -1), (1, 0), (-1, 0)]
def legal(p):
    if prob == "kings":            # every king attacks at most k others
        for r in range(h):
            for q in range(w):
                if cell(p, r, q) and sum(cell(p, r + a, q + b) for a, b in K8) > c["k"]: return False
        return True
    if prob == "grid":             # independent in the square grid; an empty cell whose 4
        for r in range(h):         # neighbours are all visible has an allowed number of them in S
            for q in range(w):
                if cell(p, r, q):
                    if cell(p, r, q + 1) or cell(p, r + 1, q): return False
                elif all(inside(r + a, q + b) for a, b in R4):
                    if sum(cell(p, r + a, q + b) for a, b in R4) not in c["allowed"]: return False
        return True
    if prob == "marking": return True
    if prob == "rook":             # r-Rook graph: independent; an empty cell whose whole cross
        r = c["r"]                 # of radius r is visible has 0, 1 or 3 cells of S on it
        arms = [(a * k, b * k) for (a, b) in R4 for k in range(1, r + 1)]
        for y in range(h):
            for q in range(w):
                if cell(p, y, q):
                    if any(cell(p, y, q + k) or cell(p, y + k, q) for k in range(1, r + 1)): return False
                elif all(inside(y + a, q + b) for a, b in arms):
                    if sum(cell(p, y + a, q + b) for a, b in arms) not in (0, 1, 3): return False
        return True
    raise SystemExit("unknown problem")
def score(p):
    if prob != "marking": return bin(p).count("1")
    return sum(1 for r in range(1, h - 1) for q in range(1, w - 1)
               if not cell(p, r, q) and sum(cell(p, r + a, q + b) for a, b in K8) >= 3)
nvalid = tight = 0; rm = (1 << w) - 1
for p in range(1 << (h * w)):
    if not legal(p): continue
    nvalid += 1; left = right = 0
    for r in range(h):
        row = (p >> (r * w)) & rm
        left |= (row & (rm >> 1)) << (r * (w - 1)); right |= (row >> 1) << (r * (w - 1))
    top = p & ((1 << ((h - 1) * w)) - 1); bot = p >> w
    val = den * score(p) + norm * (F.get(left, 0) - F.get(right, 0) + G.get(top, 0) - G.get(bot, 0))
    assert val * bd <= den * norm * bn, ("VIOLATION", p)
    tight += val * bd == den * norm * bn
print(f"{prob} {c.get('k', c.get('allowed', c.get('r')))} window {h}x{w}: {nvalid} legal fillings, {tight} tight; density <= {bn}/{bd} VERIFIED")
