"""For a fixed number of rows n, decide for ALL m whether P_n x P_m has a strong odd 4-colouring.

Columns are added one at a time.  A state is the pair (previous column, current column) such that everything
to the left is consistent; adding column j+1 checks the cells of column j.  Colours are relabelled in order of
first appearance (the conditions are invariant under permuting colours), so the state space is finite and the
set R_m of reachable states after m columns satisfies R_{m+1} = F(R_m).  Once R_{m0+c} = R_{m0}, the sequence
is periodic from m0 on, so the answer (is some state of R_m closable?) is periodic too: a rigorous
determination for every m.   usage: automaton.py n [n2 ...]   |   automaton.py three n [n2 ...]"""
import sys, itertools
def canon(prev, cur):
    mp = {}; out = []
    for c in prev + cur:
        if c not in mp: mp[c] = len(mp)
        out.append(mp[c])
    k = len(prev); return tuple(out[:k]), tuple(out[k:])
def analyse(n, M=400, K=4):
    def col_ok(left, mid, right):        # conditions for the cells of column `mid` (left/right may be None)
        for r in range(n):
            N = []
            if r: N.append(mid[r - 1])
            if r < n - 1: N.append(mid[r + 1])
            if left is not None: N.append(left[r])
            if right is not None: N.append(right[r])
            if mid[r] in N: return False
            for c in set(N):
                if N.count(c) % 2 == 0: return False
        return True
    def columns(mid):                    # candidate next columns: proper against mid and within itself
        def rec(r, acc):
            if r == n: yield tuple(acc); return
            for c in range(K):
                if c != mid[r] and (r == 0 or acc[-1] != c): acc.append(c); yield from rec(r + 1, acc); acc.pop()
        yield from rec(0, [])
    def cell_ok(left, mid, right, r):
        N = []
        if r: N.append(mid[r - 1])
        if r < n - 1: N.append(mid[r + 1])
        if left is not None: N.append(left[r])
        N.append(right[r])
        return mid[r] not in N and all(N.count(c) % 2 == 1 for c in set(N))
    def nexts(p, c):                     # all next columns nx with col_ok(p, c, nx), built row by row with pruning
        def rec(r, acc):
            if r == n: yield tuple(acc); return
            for x in range(K):
                if x != c[r] and (r == 0 or acc[-1] != x):
                    acc.append(x)
                    if cell_ok(p, c, acc, r): yield from rec(r + 1, acc)
                    acc.pop()
        yield from rec(0, [])
    first = set()
    def rec(r, acc):
        if r == n: first.add(canon((), tuple(acc))[1]); return
        for c in range(K):
            if r == 0 or acc[-1] != c: acc.append(c); rec(r + 1, acc); acc.pop()
    rec(0, [])
    R = {(None, c) for c in first}; hist = []; ans = []
    for m in range(1, M + 1):
        ans.append(any(col_ok(p, c, None) for p, c in R)); key = frozenset(R)
        if key in hist:
            m0 = hist.index(key) + 1; return ans[:-1], m0, m - m0, max(len(h) for h in hist)
        hist.append(key)
        R = {canon(c, nx) for p, c in R for nx in nexts(p, c)}
    return ans, None, None, None
def rule(n, m):
    f = lambda k, l: l % (k - 1) == 0 and (k % 2 == 0 or (l // (k - 1)) % 2 == 0)
    return f(n, m) or f(m, n)
if __name__ == "__main__":
    if sys.argv[1] == "three":            # which m admit a strong odd 3-colouring, for the given n
        for n in map(int, sys.argv[2:]):
            ans, m0, c, sz = analyse(n, K=3)
            print(f"3 colours, n={n}: reachable sets periodic from m0={m0} with period {c}; colourable m: {[m for m, a in enumerate(ans, 1) if a]}")
        sys.exit()
    for n in map(int, sys.argv[1:]):
        ans, m0, c, sz = analyse(n)
        good = [m for m, a in enumerate(ans, 1) if a]
        agree = all(a == rule(n, m) for m, a in enumerate(ans, 1) if m >= 2)
        # periodic extension agrees with the rule as well?
        ext = all(ans[m0 - 1 + ((m - m0) % c)] == rule(n, m) for m in range(len(ans) + 1, len(ans) + 20 * c * n + 1)) if m0 else None
        print(f"n={n}: reachable sets periodic from m0={m0} with period {c} (max {sz} states); 4-colourable m <= {len(ans)}: {good}; "
              f"agrees with rule: {agree}; periodic extension agrees with rule: {ext}", flush=True)
