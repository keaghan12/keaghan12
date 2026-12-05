To: Riste Škrekovski; Yair Caro; Mirko Petruševski; Zsolt Tuza
Subject: Exact odd independence densities for grids, the knight graph and hypercubes (your Problems 32, 40 and Conjecture 28)

Dear Professors Škrekovski, Caro, Petruševski and Tuza,

I am writing about the open problems in your two papers "The odd independence number of
graphs, I and II" (arXiv:2509.20763 and arXiv:2510.01897). I believe the following short
result settles several of them, and I would be grateful for your opinion on whether it is
correct and new.

Theorem. Let G be a Cayley graph of a finite abelian group with r >= 3 generators
(connection set X = -X, |X| = r). If S is an independent set and no vertex has all r of its
neighbours in S, then |S| <= (r-1)/(2r) |V(G)|. The same holds for boxes in Z^m up to a
lower-order term.

When r is even this applies to every odd independent set, and it improves your bound
(r-1)/(2r-1) for this class of graphs. Consequences:

  1. Grids: rho_od(Z^d) = 1/2 - 1/(4d) for every d >= 2 (so 3/8, 5/12, 7/16, ...).
     The matching lower bound is an explicit construction.
  2. Knight graph (Proposition 24 / Problem 32 of Part II): alpha_od <= (7/16)(n+4)^2,
     so with your construction alpha_od = (7/16) n^2 + O(n).
  3. Hypercubes (Problem 40 of Part I): alpha_od(Q_d) <= (1 - 1/d) 2^(d-1) for even d,
     with equality when d is a power of two. This agrees with your values 6 and 112 for
     d = 4 and 8.

The proof is about half a page: a vertex outside S with r-1 neighbours in S forces a
neighbouring vertex outside S with at most one neighbour in S, and a counting argument
finishes. It is in the attached note, and the finite case has been verified in Lean 4.

I want to be clear about what is not new. The planar bound 3/8 (your Problem 29) and the
refutation of Conjecture 28 (the limit is 1/2, not 1/3) were obtained and formalised by
others in October and December 2026, in the public GitHub repository
the-omega-institute/trureturing. That work also contains the hypercube lower bound. As far
as I can tell, the general theorem above, the exact values for d >= 3, the knight graph
result and the hypercube upper bound do not appear there or elsewhere, but I have not done
an exhaustive search of the older domination literature.

I should also say plainly how this was produced. I am not a professional mathematician.
The result was found and written up by an AI system (Anthropic's Claude) working under my
direction; it also wrote the Lean proof and the computer checks. I have not been able to
verify the mathematics myself beyond the machine checks, which is the main reason I am
writing to you.

Attached: the note (PDF), and the Lean file. The code for the computational checks is
available on request [or: at LINK].

If the result is correct and of interest, I would welcome your advice on what to do with
it, and I would be glad for you to use it in any way you see fit.

With thanks for your time,

[YOUR NAME]
[YOUR CITY / AFFILIATION, IF ANY]
[YOUR EMAIL]
