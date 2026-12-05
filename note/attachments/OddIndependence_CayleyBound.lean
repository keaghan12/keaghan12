import Mathlib

/-!
# Independent sets with no full neighbourhood in abelian Cayley graphs

`Γ` is a finite abelian group, `X` a symmetric set of `r ≥ 3` elements (the Cayley graph joins
`v` to `v + e` for `e ∈ X`).  If `S` is independent and no vertex has all of its `r`
neighbours in `S`, then `2 r |S| ≤ (r - 1) |Γ|`, stated without subtraction as
`2 * r * |S| + |Γ| ≤ r * |Γ|`.
-/

open Finset

set_option linter.unusedSectionVars false

namespace CayleyBound

variable {Γ : Type*} [AddCommGroup Γ] [Fintype Γ] [DecidableEq Γ]

/-- number of neighbours of `v` in `S` -/
def j (X S : Finset Γ) (v : Γ) : ℕ := (X.filter (fun e => v + e ∈ S)).card

/-- number of neighbours of `u` that lie outside `S` and have all but one neighbour in `S` -/
def c (X S : Finset Γ) (u : Γ) : ℕ :=
  (X.filter (fun f => u + f ∉ S ∧ j X S (u + f) + 1 = X.card)).card

theorem sum_j (X S : Finset Γ) : ∑ v, j X S v = X.card * S.card := by
  unfold j
  simp_rw [card_filter]
  rw [sum_comm]
  have : ∀ e ∈ X, (∑ v : Γ, if v + e ∈ S then 1 else 0) = S.card := by
    intro e _
    rw [← Equiv.sum_comp (Equiv.addRight (-e)) (fun v => if v + e ∈ S then 1 else 0)]
    simp
  rw [sum_congr rfl this]
  simp


variable {X S : Finset Γ}

/-- Step 1.  If `u + f` is outside `S` and has all but one neighbour in `S`, and `u ∉ S`,
then the only neighbour of `u` that can be in `S` is `u - f`. -/
theorem tail_nbrs (hneg : ∀ x ∈ X, -x ∈ X) (hind : ∀ v ∈ S, ∀ e ∈ X, v + e ∉ S)
    {u f : Γ} (hf : f ∈ X) (hj : j X S (u + f) + 1 = X.card) (hu : u ∉ S)
    {g : Γ} (hg : g ∈ X) (hgS : u + g ∈ S) : g = -f := by
  by_contra hne
  have hsub : X.filter (fun e => u + f + e ∈ S) ⊆ X.erase (-f) := by
    intro e he
    rw [mem_filter] at he
    rw [mem_erase]
    refine ⟨?_, he.1⟩
    rintro rfl
    apply hu
    simpa using he.2
  have hcard : (X.erase (-f)).card ≤ (X.filter (fun e => u + f + e ∈ S)).card := by
    rw [card_erase_of_mem (hneg f hf)]
    unfold j at hj
    omega
  have heq := eq_of_subset_of_card_le hsub hcard
  have hg' : g ∈ X.erase (-f) := mem_erase.mpr ⟨hne, hg⟩
  rw [← heq, mem_filter] at hg'
  apply hind (u + g) hgS f hf
  have h3 : u + g + f = u + f + g := by abel
  rw [h3]
  exact hg'.2

theorem j_le_one (hneg : ∀ x ∈ X, -x ∈ X) (hind : ∀ v ∈ S, ∀ e ∈ X, v + e ∉ S)
    {u : Γ} (hu : u ∉ S) (hc : 0 < c X S u) : j X S u ≤ 1 := by
  obtain ⟨f, hf⟩ := card_pos.mp hc
  rw [mem_filter] at hf
  have hsub : X.filter (fun e => u + e ∈ S) ⊆ {-f} := by
    intro g hg
    rw [mem_filter] at hg
    rw [mem_singleton]
    exact tail_nbrs hneg hind hf.1 hf.2.2 hu hg.1 hg.2
  have := card_le_card hsub
  simpa [j] using this

theorem c_le_one (hneg : ∀ x ∈ X, -x ∈ X) (hind : ∀ v ∈ S, ∀ e ∈ X, v + e ∉ S)
    {u : Γ} (hu : u ∉ S) (hj : 0 < j X S u) : c X S u ≤ 1 := by
  obtain ⟨g, hg⟩ := card_pos.mp hj
  rw [mem_filter] at hg
  have hsub : X.filter (fun f => u + f ∉ S ∧ j X S (u + f) + 1 = X.card) ⊆ {-g} := by
    intro f hf
    rw [mem_filter] at hf
    rw [mem_singleton]
    have := tail_nbrs hneg hind hf.1 hf.2.2 hu hg.1 hg.2
    rw [this, neg_neg]
  have := card_le_card hsub
  simpa [c] using this

theorem j_lt (hfull : ∀ v, ∃ e ∈ X, v + e ∉ S) (u : Γ) : j X S u + 1 ≤ X.card := by
  obtain ⟨e, he, hne⟩ := hfull u
  have : X.filter (fun e => u + e ∈ S) ⊂ X := filter_ssubset.mpr ⟨e, he, hne⟩
  exact card_lt_card this

theorem c_le (u : Γ) : c X S u ≤ X.card := card_filter_le _ _

/-- The local inequality at a vertex outside `S`. -/
theorem local_ineq (hneg : ∀ x ∈ X, -x ∈ X) (hind : ∀ v ∈ S, ∀ e ∈ X, v + e ∉ S)
    (hfull : ∀ v, ∃ e ∈ X, v + e ∉ S) (hr : 3 ≤ X.card) {u : Γ} (hu : u ∉ S) :
    X.card * c X S u + (X.card + 1) * j X S u + X.card
        + (if j X S u + 1 = X.card then 1 else 0)
      ≤ c X S u + X.card * X.card + X.card * (if j X S u + 1 = X.card then 1 else 0) := by
  have h1 := j_lt hfull u
  have h2 : c X S u ≤ X.card := c_le u
  rcases Nat.eq_zero_or_pos (c X S u) with hc | hc
  · rw [hc]
    split_ifs with h
    · have : j X S u = X.card - 1 := by omega
      rw [this]
      have h4 : X.card - 1 + 1 = X.card := by omega
      nlinarith
    · have : j X S u + 2 ≤ X.card := by omega
      nlinarith
  · have hj1 := j_le_one hneg hind hu hc
    have hne : ¬ (j X S u + 1 = X.card) := by omega
    simp only [hne, ite_false]
    rcases Nat.eq_zero_or_pos (j X S u) with hj | hj
    · rw [hj]; nlinarith
    · have hc1 := c_le_one hneg hind hu hj
      have : c X S u = 1 := by omega
      have : j X S u = 1 := by omega
      simp only [*]
      nlinarith


/-- Every vertex outside `S` with all but one neighbour in `S` is counted by `c` at one of
its neighbours: the number of such vertices is at most `∑_{u ∉ S} c u`. -/
theorem card_A_le (hneg : ∀ x ∈ X, -x ∈ X) (hfull : ∀ v, ∃ e ∈ X, v + e ∉ S) :
    (∑ v : Γ, if (v ∉ S ∧ j X S v + 1 = X.card) then 1 else 0)
      ≤ ∑ u : Γ, if u ∉ S then c X S u else 0 := by
  calc (∑ v : Γ, if (v ∉ S ∧ j X S v + 1 = X.card) then 1 else 0)
      ≤ ∑ v : Γ, ∑ f ∈ X, if (v - f ∉ S ∧ (v ∉ S ∧ j X S v + 1 = X.card)) then 1 else 0 := by
        apply sum_le_sum
        intro v _
        split_ifs with h
        · obtain ⟨e, he, hne⟩ := hfull v
          have hmem : -e ∈ X := hneg e he
          have hterm : (if (v - -e ∉ S ∧ (v ∉ S ∧ j X S v + 1 = X.card)) then 1 else 0) = 1 := by
            rw [sub_neg_eq_add]; simp [hne, h]
          calc 1 = (if (v - -e ∉ S ∧ (v ∉ S ∧ j X S v + 1 = X.card)) then 1 else 0) := hterm.symm
            _ ≤ _ := single_le_sum
                (f := fun f => if (v - f ∉ S ∧ (v ∉ S ∧ j X S v + 1 = X.card)) then 1 else 0)
                (fun _ _ => Nat.zero_le _) hmem
        · exact Nat.zero_le _
    _ = ∑ f ∈ X, ∑ v : Γ, if (v - f ∉ S ∧ (v ∉ S ∧ j X S v + 1 = X.card)) then 1 else 0 :=
        sum_comm
    _ = ∑ f ∈ X, ∑ u : Γ, if (u ∉ S ∧ (u + f ∉ S ∧ j X S (u + f) + 1 = X.card)) then 1 else 0 := by
        apply sum_congr rfl
        intro f _
        rw [← Equiv.sum_comp (Equiv.addRight f)
          (fun v => if (v - f ∉ S ∧ (v ∉ S ∧ j X S v + 1 = X.card)) then 1 else 0)]
        simp
    _ = ∑ u : Γ, ∑ f ∈ X, if (u ∉ S ∧ (u + f ∉ S ∧ j X S (u + f) + 1 = X.card)) then 1 else 0 :=
        sum_comm
    _ = ∑ u : Γ, if u ∉ S then c X S u else 0 := by
        apply sum_congr rfl
        intro u _
        by_cases hu : u ∈ S
        · simp [hu]
        · rw [if_pos hu]
          unfold c
          rw [card_filter]
          apply sum_congr rfl
          intro f _
          simp [hu]

theorem j_eq_zero (hind : ∀ v ∈ S, ∀ e ∈ X, v + e ∉ S) {v : Γ} (hv : v ∈ S) : j X S v = 0 := by
  unfold j
  rw [card_eq_zero, filter_eq_empty_iff]
  intro e he
  exact hind v hv e he

/-- **Main theorem.**  `Γ` a finite abelian group, `X = -X` with `|X| = r ≥ 3`; `S` independent
in `Cay(Γ, X)` and containing no full neighbourhood.  Then `2 r |S| + |Γ| ≤ r |Γ|`,
i.e. `|S| ≤ (r - 1) / (2 r) * |Γ|`. -/
theorem cayley_bound (X S : Finset Γ) (hneg : ∀ x ∈ X, -x ∈ X) (hr : 3 ≤ X.card)
    (hind : ∀ v ∈ S, ∀ e ∈ X, v + e ∉ S) (hfull : ∀ v, ∃ e ∈ X, v + e ∉ S) :
    2 * X.card * S.card + Fintype.card Γ ≤ X.card * Fintype.card Γ := by
  set r := X.card with hrdef
  -- pointwise inequality, valid at every vertex
  have hpt : ∀ u : Γ,
      r * (if u ∉ S then c X S u else 0) + (r + 1) * j X S u + r * (if u ∉ S then 1 else 0)
          + (if (u ∉ S ∧ j X S u + 1 = r) then 1 else 0)
        ≤ (if u ∉ S then c X S u else 0) + r * r * (if u ∉ S then 1 else 0)
          + r * (if (u ∉ S ∧ j X S u + 1 = r) then 1 else 0) := by
    intro u
    by_cases hu : u ∈ S
    · simp [hu, j_eq_zero hind hu]
    · have := local_ineq hneg hind hfull hr hu
      simp only [hu, not_false_eq_true, ite_true, true_and, mul_one]
      linarith
  have hsum := sum_le_sum (fun u (_ : u ∈ (univ : Finset Γ)) => hpt u)
  simp only [sum_add_distrib, ← mul_sum] at hsum
  have hA := card_A_le (X := X) (S := S) hneg hfull
  have hJ := sum_j X S
  have hT : (∑ u : Γ, if u ∉ S then 1 else 0) + S.card = Fintype.card Γ := by
    have h1 : (∑ u : Γ, if u ∉ S then 1 else 0) = (univ.filter (fun u => u ∉ S)).card := by
      rw [card_filter]
    have h2 : (univ.filter (fun u : Γ => u ∉ S)) = Sᶜ := by
      ext u; simp
    rw [h1, h2, card_compl]
    have := card_le_univ S
    omega
  set Cs := ∑ u : Γ, if u ∉ S then c X S u else 0
  set a := ∑ u : Γ, if (u ∉ S ∧ j X S u + 1 = r) then 1 else 0
  set τ := ∑ u : Γ, if u ∉ S then 1 else 0
  set N := Fintype.card Γ
  rw [hJ] at hsum
  have hmul : r * a + Cs ≤ r * Cs + a := by nlinarith
  have h5 : r * ((r + 1) * S.card + τ) ≤ r * (r * τ) := by nlinarith
  have h6 : (r + 1) * S.card + τ ≤ r * τ := Nat.le_of_mul_le_mul_left h5 (by omega)
  have h7 : N = τ + S.card := hT.symm
  rw [h7]
  nlinarith

end CayleyBound

#print axioms CayleyBound.cayley_bound
