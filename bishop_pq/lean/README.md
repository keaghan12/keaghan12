# Lean 4 proof of the bishop theorem

`BishopPQ.lean` (Lean 4.35.0, Mathlib v4.35.0). A cell is a pair in `Fin p × Fin q`;
`Adj` is "different cells on a common diagonal"; `OddIndep S` says S is independent and
every cell outside S has zero or an odd number of neighbours in S; `StrongOdd c` says every
colour class of c is odd independent. Main statements:

```lean
theorem BishopPQ.alpha_od (hp : 2 ≤ p) (hpq : p ≤ q) :
    (∃ S : Finset (Cell p q), OddIndep S ∧ S.card = 2 * ((q - 1) / (p + 1)) + 2) ∧
    ∀ S : Finset (Cell p q), OddIndep S → S.card ≤ 2 * ((q - 1) / (p + 1)) + 2

theorem BishopPQ.chi_so (hp : 2 ≤ p) (hq : p + 1 ≤ q) :
    (∃ c : Cell p q → Fin (p * (p + 1) / 2), StrongOdd c) ∧
    ∀ (n : ℕ) (c : Cell p q → Fin n), StrongOdd c → p * (p + 1) / 2 ≤ n

theorem BishopPQ.chi_so_square (hp : 0 < p) :
    (∃ c : Cell p p → Fin ((p * p + 1) / 2), StrongOdd c) ∧
    ∀ (n : ℕ) (c : Cell p p → Fin n), StrongOdd c → (p * p + 1) / 2 ≤ n
```

(`/` is natural-number division, so these are the floor and ceiling in the README one
level up.) `#print axioms` reports only `propext`, `Classical.choice`, `Quot.sound`
(no `sorry`). Build: `lake exe cache get && lake build`.

**What is and is not formalised.** Everything in the theorem is formalised, directly from
the definitions (the reduction "claw-free, so distance ≥ 3" is proved inside the file, not
assumed). What a reader still has to check by eye is that `Adj`, `OddIndep` and `StrongOdd`
say what the paper means; they are about 10 lines.
