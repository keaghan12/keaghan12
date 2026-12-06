"""Billiard parity test for strong odd 4-colourings of the n x m grid, and the conjectured arithmetic rule."""
import sys
def billiard_ok(n, m):
    """Ball on cells, moving diagonally, reflecting at boundary cells, starting/ending at corners.
    Passing through an interior cell flips the state; necessary: every corner-to-corner path has an even
    number of flips, and so has every closed orbit."""
    corner = lambda a, b: a in (0, n - 1) and b in (0, m - 1)
    interior = lambda a, b: 0 < a < n - 1 and 0 < b < m - 1
    def leave(a, b, da, db):     # direction in which the ball leaves cell (a, b) after arriving with (da, db)
        if not 0 <= a + da < n: da = -da
        if not 0 <= b + db < m: db = -db
        return da, db
    seen = set()
    def walk(a, b, da, db):      # start: ball at non-corner cell (a,b) about to leave in direction (da,db); returns flips or None
        start = (a, b, da, db); flips = 0; x, y, dx, dy = start
        while True:
            seen.add((x, y, dx, dy))
            x, y = x + dx, y + dy
            if corner(x, y): return ("corner", flips)
            flips += interior(x, y)
            dx, dy = leave(x, y, dx, dy)
            if (x, y, dx, dy) == start: return ("closed", flips)
    for (a, b) in [(0, 0), (0, m - 1), (n - 1, 0), (n - 1, m - 1)]:
        da = 1 if a == 0 else -1; db = 1 if b == 0 else -1
        x, y = a + da, b + db
        if corner(x, y): continue
        f0 = interior(x, y); dx, dy = leave(x, y, da, db)
        kind, fl = walk(x, y, dx, dy)
        assert kind == "corner"
        if (f0 + fl) % 2: return False
    for a in range(n):
        for b in range(m):
            if corner(a, b): continue
            for da in (1, -1):
                for db in (1, -1):
                    if not (0 <= a + da < n and 0 <= b + db < m) or (a, b, da, db) in seen: continue
                    kind, fl = walk(a, b, da, db)
                    if kind == "closed" and fl % 2: return False
    return True
def rule(n, m):
    f = lambda k, l: l % (k - 1) == 0 and (k % 2 == 0 or (l // (k - 1)) % 2 == 0)
    return f(n, m) or f(m, n)
if __name__ == "__main__":
    N = int(sys.argv[1])
    for n in range(2, N + 1):
        print(f"{n:2d}: " + " ".join((" ." if m < n else (" Y" if billiard_ok(n, m) else " -") + ("" if billiard_ok(n, m) == rule(n, m) else "!")) for m in range(2, N + 1)))
