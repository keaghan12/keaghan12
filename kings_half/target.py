"""Feasibility search: is there a p x q torus arrangement with strictly more than 3pq/5 kings?"""
import sys, torus
p, q, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
t = (3 * p * q) // 5 + 1
st, val, _, X = torus.solve(p, q, tl, 4, target=t)
print(f"{p}x{q} target {t} ({t/(p*q):.4f}): {st}", flush=True)
if X:
    assert torus.check(X) >= t
    print("COUNTEREXAMPLE"); print("\n".join("".join("K" if v else "." for v in row) for row in X), flush=True)
