To: Riste.Skrekovski@fmf.uni-lj.si; yacaro@kvgeva.org.il; mirko.petrushevski@mf.edu.mk; tuza.zsolt@renyi.hu
Subject: Possible answers to a few open problems from your odd independence papers

Hi all,

The recent Riemann Hypothesis news got me curious about how Lean proofs actually work, so
I've been teaching myself, using Claude (Anthropic's AI) to explore chess-related problems
as practice. That led me to your two papers:

  - "The odd independence number of graphs, I: Foundations and classical classes"
  - "The odd independence number of graphs, II: Finite and infinite grids and chessboard
    graphs"

Along the way Claude came up with something that might be useful to you:

  In a Cayley graph of a finite abelian group with r >= 3 generators, an independent set
  that contains no full neighbourhood has at most (r-1)/(2r) of the vertices.

For even r that covers odd independent sets, and it seems to give:

  - Knight graph: alpha_od = (7/16) n^2 + O(n)          (Problem 32 in Part II)
  - Grids: rho_od(Z^d) = 1/2 - 1/(4d) for all d >= 2    (3/8, 5/12, 7/16, ...)
  - Hypercubes: alpha_od(Q_d) <= (1 - 1/d) 2^(d-1) for even d, exact when d is a power
    of two                                              (Problem 40 in Part I)

The proof is about half a page and the finite case checks in Lean. Both are attached.

Two caveats. The maths is the AI's, not mine, and I can't check it beyond "Lean accepts it".
And some nearby results already exist: the 3/8 bound for the plane and the refutation of
Conjecture 28 were done by others recently (github.com/the-omega-institute/trureturing).
As far as I could tell the items above are not there, but I may have missed something.

I'm not planning to publish this. If it's correct and useful, it's yours to use. If it's
wrong or already known, I'd love to hear that too.

Thanks for the papers,

[YOUR NAME]
[YOUR EMAIL]

Attachments: note.pdf, CayleyBound.lean
