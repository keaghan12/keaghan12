import sys, time
from template import solve
k = int(sys.argv[1])
for n in map(int, sys.argv[2:]):
    t = time.time(); T = solve(n, n, k); print(n, k, "OK" if T else "UNSAT", round(time.time() - t, 1), flush=True)
