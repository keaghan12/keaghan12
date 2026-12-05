# Lean 4 proof of the main theorem

`CayleyBound.lean` (Lean 4.35.0, Mathlib v4.35.0) proves

```lean
theorem CayleyBound.cayley_bound {Γ : Type*} [AddCommGroup Γ] [Fintype Γ] [DecidableEq Γ]
    (X S : Finset Γ) (hneg : ∀ x ∈ X, -x ∈ X) (hr : 3 ≤ X.card)
    (hind : ∀ v ∈ S, ∀ e ∈ X, v + e ∉ S) (hfull : ∀ v, ∃ e ∈ X, v + e ∉ S) :
    2 * X.card * S.card + Fintype.card Γ ≤ X.card * Fintype.card Γ
```

In words: Γ a finite abelian group, X a symmetric set of r >= 3 elements, S independent in
Cay(Γ, X) (`hind`) and containing no full neighbourhood (`hfull`); then
2 r |S| + |Γ| <= r |Γ|, i.e. |S| <= (r-1)/(2r) |Γ|.

`#print axioms` reports only `propext`, `Classical.choice`, `Quot.sound` (no `sorry`).

Build: `lake exe cache get && lake build` (the cache comes from cache.mathlib.org).

**What is and is not formalised.**  Formalised: the finite theorem above, which is the whole
upper-bound argument (Theorem 1 of `note/note.tex`, finite case).  Not formalised: the
passage to boxes in Z^m by embedding in a torus, the specialisations (grid, knight,
hypercube), and the lower-bound constructions; those are checked by the scripts in
`cayley_bound/` and `odd_grid_highdim/`.
