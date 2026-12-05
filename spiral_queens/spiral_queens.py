"""OEIS A395348 / A395349: two players alternately place queens on the square spiral
(cells numbered from 0); each takes the smallest unoccupied cell not attacked by an
opposing queen.  Checks the conjectured recurrences (R. Zaman, Nov 18 2026):
    A395348: a(n+4) = a(n) + 8n + 34  for n >= 2      (Black)
    A395349: a(n+4) = a(n) + 8n + 38                  (Red)
"""
import sys
def spiral():
    x = y = 0; yield (0, 0)
    step = 1
    while True:
        for dx, dy, k in ((1, 0, step), (0, 1, step), (-1, 0, step + 1), (0, -1, step + 1)):
            for _ in range(k):
                x += dx; y += dy; yield (x, y)
        step += 2
def run(N):
    gen = spiral(); cells = []
    def cell(i):
        while len(cells) <= i: cells.append(next(gen))
        return cells[i]
    occ = set()
    lines = [(set(), set(), set(), set()), (set(), set(), set(), set())]  # per colour: rows, cols, diag, anti
    ptr = [0, 0]; seq = [[], []]
    def attacked(p, col):
        r, c, d, a = lines[col]
        return p[1] in r or p[0] in c or (p[0] - p[1]) in d or (p[0] + p[1]) in a
    turn = 0
    while len(seq[1]) < N:
        opp = 1 - turn
        i = ptr[turn]
        while True:
            p = cell(i)
            if i not in occ and not attacked(p, opp): break
            i += 1
        ptr[turn] = i + 1
        occ.add(i); seq[turn].append(i)
        r, c, d, a = lines[turn]; r.add(p[1]); c.add(p[0]); d.add(p[0] - p[1]); a.add(p[0] + p[1])
        turn = opp
    return seq
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    B, R = run(N)
    print("Black:", B[:20]); print("Red:  ", R[:20])
    for name, s, c, n0 in (("A395348", B, 34, 2), ("A395349", R, 38, 0)):
        bad = [n for n in range(n0, len(s) - 4) if s[n + 4] != s[n] + 8 * n + c]
        print(name, "terms", len(s), "first failures of conjecture:", bad[:10], "count", len(bad))
        if bad:
            n = bad[0]; print(f"  n={n}: a(n+4)={s[n+4]} but a(n)+8n+{c}={s[n]+8*n+c}")
