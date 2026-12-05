To: Riste Škrekovski; Yair Caro; Mirko Petruševski; Zsolt Tuza
Subject: A possible answer to some open problems in your odd independence papers (knight graph, grids, hypercubes)

Dear Professors Škrekovski, Caro, Petruševski and Tuza,

I am a young professional, not a mathematician. I have been teaching myself how formal
proofs in Lean work, and to have something concrete to learn on I have been using an AI
system (Anthropic's Claude) to explore chess-related problems. That led us to your two
papers "The odd independence number of graphs, I and II" (arXiv:2509.20763 and
arXiv:2510.01897).

In the course of this, Claude produced a short theorem that appears to settle several of
your open problems, together with a Lean proof of its main case. I am passing it on to you
because you are the people best placed to judge whether it is correct and new, and because
I have no plans to publish it myself.

Theorem. Let G be a Cayley graph of a finite abelian group with r >= 3 generators
(connection set X = -X, |X| = r). If S is an independent set and no vertex has all r of its
neighbours in S, then |S| <= (r-1)/(2r) |V(G)|. The same holds for boxes in Z^m up to a
lower-order term.

When r is even this applies to every odd independent set, and it improves the bound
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
finishes. It is in the attached note. The finite case of the theorem has been checked in
Lean 4 (file attached); the extension to boxes, the three consequences above and the
constructions are checked only by the written argument and by computer search on small
cases.

Two things I should be clear about.

First, not all of this area is untouched. The planar bound 3/8 (your Problem 29) and the
refutation of Conjecture 28 (the limit is 1/2, not 1/3) were obtained and formalised by
others in October and December 2026, in the public GitHub repository
the-omega-institute/trureturing, which also contains the hypercube lower bound. As far as
we could find, the general theorem, the exact grid values for d >= 3, the knight graph
result and the hypercube upper bound do not appear there or elsewhere, but the search was
not exhaustive.

Second, the mathematics is Claude's, not mine. My part was choosing the direction and
asking the questions. I cannot verify the proof myself beyond the fact that Lean accepts
it, which is the main reason I am writing to you rather than posting it anywhere.

If it is correct and useful, please feel free to use it in your own work. An
acknowledgement would be a nice thing to have, but I leave that entirely to you. And if
it turns out to be wrong or already known, I would be grateful to hear that too, since
either answer helps me learn.

With thanks for your time,

[YOUR NAME]
[YOUR CITY]
[YOUR EMAIL]

Attachments: note.pdf (statement and proof), CayleyBound.lean (Lean 4 proof of the finite case)
