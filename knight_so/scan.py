import sys
from chi import colour
for p in range(1, 9):
    for q in range(p, 9):
        if p * q < 4 or (p == 8 and q == 8): continue
        r = colour("torus", p, q, 4, 20)
        if r:
            print("torus", p, q); [print("  " + " ".join(map(str, row))) for row in r]; sys.stdout.flush()
print("done")
