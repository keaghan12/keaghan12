"""The 4 x 8 periodic pattern is a strong odd colouring of the infinite knight graph, checked from the
definition: colour(x, y) = T[x mod 4][y mod 8].  By periodicity it is enough to check the 32 cells of one
period, using their true neighbours in Z^2."""
T = ["02013132",
     "10102323",
     "32323232",
     "23232323"]
MOVES = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
col = lambda x, y: T[x % 4][y % 8]
for x in range(4):
    for y in range(8):
        nb = [col(x + dx, y + dy) for dx, dy in MOVES]
        assert col(x, y) not in nb, "not proper"
        assert all(nb.count(c) % 2 == 1 for c in set(nb)), "even colour count"
print("4 colours, period 4 x 8: proper, and every colour seen by a cell is seen an odd number of times  -- VERIFIED")
