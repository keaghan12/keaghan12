import sys, time
from template import solve
for a_, b_ in [(14, 14), (22, 22), (22, 14), (14, 16), (16, 16), (14, 15)]:
    for r in range(2, a_ - 9):
        t = time.time(); T = solve(a_, b_, 4, r, r if a_ == b_ else (b_ - 8) // 2)
        print(a_, b_, "seam", r, "OK" if T else "UNSAT", round(time.time() - t, 1), flush=True)
        if T: break
