/-
Odd independence and strong odd colourings of the bishop graph on a p x q board
(Problem 31 of Caro, Petruševski, Škrekovski, Tuza, arXiv:2510.01897).
Rows and columns are 0-indexed: a cell is a pair in `Fin p × Fin q`.
-/
import Mathlib

namespace BishopPQ

abbrev Cell (p q : ℕ) := Fin p × Fin q

variable {p q : ℕ}

/-- Two different cells on a common diagonal. -/
def Adj (x y : Cell p q) : Prop :=
  x ≠ y ∧ ((x.1 : ℕ) + y.2 = y.1 + x.2 ∨ (x.1 : ℕ) + x.2 = y.1 + y.2)

instance (x y : Cell p q) : Decidable (Adj x y) := by unfold Adj; infer_instance

/-- Odd independent set: independent, and every cell outside it is attacked from the set
either not at all or an odd number of times. -/
def OddIndep (S : Finset (Cell p q)) : Prop :=
  (∀ x ∈ S, ∀ y ∈ S, ¬ Adj x y) ∧
  ∀ v, v ∉ S → (S.filter (fun x => Adj v x)).card = 0 ∨ Odd (S.filter (fun x => Adj v x)).card

/-- A strong odd colouring: every colour class is an odd independent set. -/
def StrongOdd {κ : Type*} [DecidableEq κ] (c : Cell p q → κ) : Prop :=
  ∀ k, OddIndep (Finset.univ.filter (fun x => c x = k))

/-- Distance at least 3. -/
def Far (x y : Cell p q) : Prop := ¬ Adj x y ∧ ∀ v : Cell p q, ¬ (Adj v x ∧ Adj v y)

lemma cell_eq_iff (x y : Cell p q) : x = y ↔ (x.1 : ℕ) = y.1 ∧ (x.2 : ℕ) = y.2 := by
  rw [Prod.ext_iff, Fin.ext_iff, Fin.ext_iff]

lemma adj_iff (x y : Cell p q) : Adj x y ↔
    ¬ ((x.1 : ℕ) = y.1 ∧ (x.2 : ℕ) = y.2) ∧
      ((x.1 : ℕ) + y.2 = y.1 + x.2 ∨ (x.1 : ℕ) + x.2 = y.1 + y.2) := by
  unfold Adj; rw [Ne, cell_eq_iff]

lemma oddIndep_of_far {S : Finset (Cell p q)}
    (h : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → Far x y) : OddIndep S := by
  refine ⟨fun x hx y hy hxy => (h x hx y hy hxy.1).1 hxy, fun v _ => ?_⟩
  have h1 : (S.filter (fun x => Adj v x)).card ≤ 1 := by
    rw [Finset.card_le_one]
    intro a ha b hb
    rw [Finset.mem_filter] at ha hb
    by_contra hab
    exact (h a ha.1 b hb.1 hab).2 v ⟨ha.2, hb.2⟩
  rcases Nat.lt_or_ge (S.filter (fun x => Adj v x)).card 1 with h0 | h0
  · left; omega
  · right; have : (S.filter (fun x => Adj v x)).card = 1 := by omega
    rw [this]; exact odd_one

lemma adj_of_main {v u w : Cell p q} (hu : (v.1 : ℕ) + u.2 = u.1 + v.2)
    (hw : (v.1 : ℕ) + w.2 = w.1 + v.2) (hne : u ≠ w) : Adj u w := by
  rw [adj_iff]; rw [Ne, cell_eq_iff] at hne; omega

lemma adj_of_anti {v u w : Cell p q} (hu : (v.1 : ℕ) + v.2 = u.1 + u.2)
    (hw : (v.1 : ℕ) + v.2 = w.1 + w.2) (hne : u ≠ w) : Adj u w := by
  rw [adj_iff]; rw [Ne, cell_eq_iff] at hne; omega

/-- In an odd independent set no outside cell is attacked twice (the graph is claw-free). -/
lemma nbr_unique {S : Finset (Cell p q)} (hS : OddIndep S) {v x y : Cell p q}
    (hv : v ∉ S) (hx : x ∈ S) (hy : y ∈ S) (hvx : Adj v x) (hvy : Adj v y) : x = y := by
  by_contra hne
  have hxF : x ∈ S.filter (fun x => Adj v x) := Finset.mem_filter.2 ⟨hx, hvx⟩
  have hyF : y ∈ S.filter (fun x => Adj v x) := Finset.mem_filter.2 ⟨hy, hvy⟩
  have h2 : 2 ≤ (S.filter (fun x => Adj v x)).card := by
    have hsub : ({x, y} : Finset (Cell p q)) ⊆ S.filter (fun x => Adj v x) := by
      intro z hz
      rw [Finset.mem_insert, Finset.mem_singleton] at hz
      rcases hz with rfl | rfl <;> assumption
    have := Finset.card_le_card hsub
    rwa [Finset.card_pair hne] at this
  have h3 : 3 ≤ (S.filter (fun x => Adj v x)).card := by
    rcases hS.2 v hv with h0 | ⟨k, hk⟩ <;> omega
  have hz : ∃ z ∈ S.filter (fun x => Adj v x), z ≠ x ∧ z ≠ y := by
    by_contra hcon
    have hsub : S.filter (fun x => Adj v x) ⊆ ({x, y} : Finset (Cell p q)) := by
      intro z hz
      rw [Finset.mem_insert, Finset.mem_singleton]
      by_cases hzx : z = x
      · exact Or.inl hzx
      · by_cases hzy : z = y
        · exact Or.inr hzy
        · exact absurd ⟨z, hz, hzx, hzy⟩ hcon
    have := Finset.card_le_card hsub
    rw [Finset.card_pair hne] at this
    omega
  obtain ⟨z, hzF, hzx, hzy⟩ := hz
  rw [Finset.mem_filter] at hzF
  have hxy := hS.1 x hx y hy
  have hxz := hS.1 x hx z hzF.1
  have hyz := hS.1 y hy z hzF.1
  have hvz := hzF.2
  rcases hvx.2 with h1 | h1 <;> rcases hvy.2 with h2 | h2 <;> rcases hvz.2 with h3 | h3 <;>
    first
    | exact hxy (adj_of_main h1 h2 hne)
    | exact hxy (adj_of_anti h1 h2 hne)
    | exact hxz (adj_of_main h1 h3 (Ne.symm hzx))
    | exact hxz (adj_of_anti h1 h3 (Ne.symm hzx))
    | exact hyz (adj_of_main h2 h3 (Ne.symm hzy))
    | exact hyz (adj_of_anti h2 h3 (Ne.symm hzy))

/-- Two same-coloured cells whose columns differ by at most `p` are at distance at most 2. -/
lemma close_not_far (hpq : p ≤ q) {x y : Cell p q} (hne : x ≠ y)
    (hcol : ((x.1 : ℕ) + x.2) % 2 = ((y.1 : ℕ) + y.2) % 2)
    (hd : (x.2 : ℕ) ≤ y.2 + p ∧ (y.2 : ℕ) ≤ x.2 + p) :
    Adj x y ∨ ∃ v : Cell p q, Adj v x ∧ Adj v y := by
  by_cases hadj : Adj x y
  · exact Or.inl hadj
  right
  obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := x
  obtain ⟨⟨a', ha'⟩, ⟨b', hb'⟩⟩ := y
  rw [adj_iff] at hadj
  rw [Ne, cell_eq_iff] at hne
  simp only at hcol hd hadj hne
  have key : ∃ r c : ℕ, r < p ∧ c < q ∧
      ((r + b = a + c ∧ r + c = a' + b') ∨ (r + c = a + b ∧ r + b' = a' + c)) := by
    by_cases h1 : b ≤ a + a' + b' ∧ a ≤ a' + b' + b ∧ a + a' + b' < 2 * p + b ∧
        a' + b' + b < 2 * q + a
    · exact ⟨(a + a' + b' - b) / 2, (a' + b' + b - a) / 2, by omega, by omega, by omega⟩
    · exact ⟨(a + b + a' - b') / 2, (a + b + b' - a') / 2, by omega, by omega, by omega⟩
  obtain ⟨r, c, hr, hc, hrc⟩ := key
  refine ⟨(⟨r, hr⟩, ⟨c, hc⟩), ?_, ?_⟩ <;> rw [adj_iff] <;> simp only <;> omega

/-- Same-coloured members of an odd independent set are at least `p + 1` columns apart. -/
lemma cols_apart (hpq : p ≤ q) {S : Finset (Cell p q)} (hS : OddIndep S) {x y : Cell p q}
    (hx : x ∈ S) (hy : y ∈ S) (hne : x ≠ y)
    (hcol : ((x.1 : ℕ) + x.2) % 2 = ((y.1 : ℕ) + y.2) % 2) :
    (x.2 : ℕ) + p < y.2 ∨ (y.2 : ℕ) + p < x.2 := by
  by_contra hcon
  rcases close_not_far hpq hne hcol (by omega) with hadj | ⟨v, hvx, hvy⟩
  · exact hS.1 x hx y hy hadj
  · have hvS : v ∉ S := fun hv => hS.1 v hv x hx hvx
    exact hne (nbr_unique hS hvS hx hy hvx hvy)

lemma div_lt_of_add_lt {b b' : ℕ} (h : b + p < b') : b / (p + 1) < b' / (p + 1) := by
  have h1 : (b + (p + 1)) / (p + 1) ≤ b' / (p + 1) := Nat.div_le_div_right (by omega)
  rw [Nat.add_div_right b (show 0 < p + 1 by omega)] at h1
  omega

/-- Upper bound for the odd independence number. -/
theorem card_le (hpq : p ≤ q) {S : Finset (Cell p q)} (hS : OddIndep S) :
    S.card ≤ 2 * ((q - 1) / (p + 1)) + 2 := by
  have hinj : Set.InjOn (fun x : Cell p q => (((x.1 : ℕ) + x.2) % 2, (x.2 : ℕ) / (p + 1)))
      (S : Set (Cell p q)) := by
    intro x hx y hy hxy
    by_contra hne
    simp only [Prod.mk.injEq] at hxy
    rcases cols_apart hpq hS hx hy hne hxy.1 with h | h
    · have := div_lt_of_add_lt h; omega
    · have := div_lt_of_add_lt h; omega
  have hmaps : ∀ x ∈ S, (fun x : Cell p q => (((x.1 : ℕ) + x.2) % 2, (x.2 : ℕ) / (p + 1))) x ∈
      Finset.range 2 ×ˢ Finset.range ((q - 1) / (p + 1) + 1) := by
    intro x _
    rw [Finset.mem_product, Finset.mem_range, Finset.mem_range]
    refine ⟨Nat.mod_lt _ (by norm_num), Nat.lt_succ_of_le (Nat.div_le_div_right ?_)⟩
    have := x.2.isLt; omega
  have := Finset.card_le_card_of_injOn _ hmaps hinj
  rw [Finset.card_product, Finset.card_range, Finset.card_range] at this
  omega

/-! ### Block arithmetic: columns are cut into blocks of width `p + 1`. -/

lemma block_eq {b b' : ℕ} (h : b / (p + 1) = b' / (p + 1)) :
    b + b' % (p + 1) = b' + b % (p + 1) := by
  have h1 := Nat.div_add_mod b (p + 1)
  have h2 := Nat.div_add_mod b' (p + 1)
  rw [h] at h1
  omega

lemma block_rel {b b' : ℕ} (h : b / (p + 1) < b' / (p + 1)) :
    (b' / (p + 1) = b / (p + 1) + 1 ∧ b' + b % (p + 1) = b + b' % (p + 1) + (p + 1)) ∨
    (b' / (p + 1) = b / (p + 1) + 2 ∧ b' + b % (p + 1) = b + b' % (p + 1) + 2 * (p + 1)) ∨
    (b / (p + 1) + 3 ≤ b' / (p + 1) ∧ b + b' % (p + 1) + 3 * (p + 1) ≤ b' + b % (p + 1)) := by
  have h1 := Nat.div_add_mod b (p + 1)
  have h2 := Nat.div_add_mod b' (p + 1)
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_lt h
  have e : (p + 1) * (b' / (p + 1)) = (p + 1) * (b / (p + 1)) + (p + 1) * k + (p + 1) := by
    rw [hk]; ring
  rcases Nat.lt_or_ge k 2 with hk2 | hk2
  · have hk01 : k = 0 ∨ k = 1 := by omega
    rcases hk01 with rfl | rfl
    · left; refine ⟨by omega, ?_⟩; rw [Nat.mul_zero] at e; omega
    · right; left; refine ⟨by omega, ?_⟩; rw [Nat.mul_one] at e; omega
  · right; right
    have : (p + 1) * 2 ≤ (p + 1) * k := Nat.mul_le_mul_left _ hk2
    refine ⟨by omega, by omega⟩

/-! ### Lower bound for the odd independence number -/

/-- Cells in columns `0, p+1, 2(p+1), ...`, rows `0, 1` in even blocks and `p-1, p-2` in odd ones. -/
def packSet (p q : ℕ) : Finset (Cell p q) :=
  Finset.univ.filter (fun x => (x.2 : ℕ) % (p + 1) = 0 ∧
    (if ((x.2 : ℕ) / (p + 1)) % 2 = 0 then (x.1 : ℕ) < 2 else p ≤ (x.1 : ℕ) + 2))

lemma packSet_far (hp : 2 ≤ p) : ∀ x ∈ packSet p q, ∀ y ∈ packSet p q, x ≠ y → Far x y := by
  intro x hx y hy hne
  simp only [packSet, Finset.mem_filter, Finset.mem_univ, true_and] at hx hy
  obtain ⟨hx0, hx1⟩ := hx
  obtain ⟨hy0, hy1⟩ := hy
  rw [Ne, cell_eq_iff] at hne
  have hxa := x.1.isLt
  have hya := y.1.isLt
  rcases lt_trichotomy ((x.2 : ℕ) / (p + 1)) ((y.2 : ℕ) / (p + 1)) with h | h | h
  · rcases block_rel h with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> split_ifs at hx1 hy1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega
  · have h2 := block_eq h
    rw [h] at hx1
    split_ifs at hx1 hy1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega
  · rcases block_rel h with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> split_ifs at hx1 hy1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega

lemma packSet_card_ge (hp : 2 ≤ p) (hpq : p ≤ q) :
    2 * ((q - 1) / (p + 1)) + 2 ≤ (packSet p q).card := by
  have hp0 : 0 < p := by omega
  have hq0 : 0 < q := by omega
  let g : ℕ × ℕ → Cell p q := fun ti =>
    (⟨(if ti.2 % 2 = 0 then ti.1 else p - 1 - ti.1) % p, Nat.mod_lt _ hp0⟩,
     ⟨(ti.2 * (p + 1)) % q, Nat.mod_lt _ hq0⟩)
  have hcolumn : ∀ i, i < (q - 1) / (p + 1) + 1 → (i * (p + 1)) % q = i * (p + 1) := by
    intro i hi
    apply Nat.mod_eq_of_lt
    have h1 : i * (p + 1) ≤ ((q - 1) / (p + 1)) * (p + 1) := Nat.mul_le_mul_right _ (by omega)
    have h2 := Nat.div_mul_le_self (q - 1) (p + 1)
    omega
  have hmaps : ∀ ti ∈ Finset.range 2 ×ˢ Finset.range ((q - 1) / (p + 1) + 1),
      g ti ∈ packSet p q := by
    rintro ⟨t, i⟩ hti
    rw [Finset.mem_product, Finset.mem_range, Finset.mem_range] at hti
    simp only [packSet, Finset.mem_filter, Finset.mem_univ, true_and, g]
    rw [hcolumn i hti.2, Nat.mul_mod_left, Nat.mul_div_cancel _ (show 0 < p + 1 by omega)]
    refine ⟨rfl, ?_⟩
    have ht := hti.1
    simp only at ht
    split_ifs with h
    · rw [Nat.mod_eq_of_lt (by omega)]; exact ht
    · rw [Nat.mod_eq_of_lt (by omega)]; omega
  have hinj : Set.InjOn g ((Finset.range 2 ×ˢ Finset.range ((q - 1) / (p + 1) + 1) :
      Finset (ℕ × ℕ)) : Set (ℕ × ℕ)) := by
    rintro ⟨t, i⟩ hti ⟨t', i'⟩ hti' h
    rw [Finset.mem_coe, Finset.mem_product, Finset.mem_range, Finset.mem_range] at hti hti'
    simp only [g, Prod.mk.injEq, Fin.mk.injEq] at h
    obtain ⟨hrow, hcolm⟩ := h
    rw [hcolumn i hti.2, hcolumn i' hti'.2] at hcolm
    have hi : i = i' := Nat.eq_of_mul_eq_mul_right (show 0 < p + 1 by omega) hcolm
    subst hi
    have ht := hti.1
    have ht' := hti'.1
    simp only at ht ht'
    have : t = t' := by
      split_ifs at hrow
      · rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at hrow; exact hrow
      · rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at hrow; omega
    rw [this]
  have := Finset.card_le_card_of_injOn g hmaps hinj
  rw [Finset.card_product, Finset.card_range, Finset.card_range] at this
  omega

/-- **Odd independence number** of the bishop graph on a `p x q` board, `2 ≤ p ≤ q`:
there is an odd independent set of size `2⌊(q-1)/(p+1)⌋ + 2`, and none is larger. -/
theorem alpha_od (hp : 2 ≤ p) (hpq : p ≤ q) :
    (∃ S : Finset (Cell p q), OddIndep S ∧ S.card = 2 * ((q - 1) / (p + 1)) + 2) ∧
    ∀ S : Finset (Cell p q), OddIndep S → S.card ≤ 2 * ((q - 1) / (p + 1)) + 2 := by
  refine ⟨⟨packSet p q, oddIndep_of_far (packSet_far hp), ?_⟩, fun S hS => card_le hpq hS⟩
  exact le_antisymm (card_le hpq (oddIndep_of_far (packSet_far hp))) (packSet_card_ge hp hpq)

/-! ### Strong odd colourings: lower bound -/

theorem colours_ge (hpq : p ≤ q) {κ : Type*} [Fintype κ] [DecidableEq κ]
    (c : Cell p q → κ) (hc : StrongOdd c) :
    (p * min q (p + 1) + 1) / 2 ≤ Fintype.card κ := by
  have hm : min q (p + 1) ≤ q := Nat.min_le_left _ _
  let emb : Fin p × Fin (min q (p + 1)) → Cell p q := fun w => (w.1, Fin.castLE hm w.2)
  have hemb : Function.Injective emb := by
    intro w w' h
    simp only [emb, Prod.mk.injEq] at h
    exact Prod.ext h.1 (Fin.castLE_injective hm h.2)
  let U : Finset (Cell p q) := Finset.univ.image emb
  have hU : U.card = p * min q (p + 1) := by
    rw [Finset.card_image_of_injective _ hemb, Finset.card_univ, Fintype.card_prod,
      Fintype.card_fin, Fintype.card_fin]
  have hUcol : ∀ x ∈ U, (x.2 : ℕ) < p + 1 := by
    intro x hx
    obtain ⟨w, _, rfl⟩ := Finset.mem_image.1 hx
    have := w.2.isLt
    simp only [emb, Fin.val_castLE]
    omega
  have hclass : ∀ T : Finset (Cell p q), T ⊆ U →
      (∀ x ∈ T, ∀ y ∈ T, ((x.1 : ℕ) + x.2) % 2 = ((y.1 : ℕ) + y.2) % 2) →
      T.card ≤ Fintype.card κ := by
    intro T hT hpar
    rw [← Finset.card_univ]
    apply Finset.card_le_card_of_injOn c (fun _ _ => Finset.mem_univ _)
    intro x hx y hy hxy
    by_contra hne
    have hSx : x ∈ Finset.univ.filter (fun z => c z = c x) := by simp
    have hSy : y ∈ Finset.univ.filter (fun z => c z = c x) := by simp [hxy]
    have h1 := hUcol x (hT hx)
    have h2 := hUcol y (hT hy)
    rcases cols_apart hpq (hc (c x)) hSx hSy hne (hpar x hx y hy) with h | h <;> omega
  have h0 := hclass (U.filter (fun x => ((x.1 : ℕ) + x.2) % 2 = 0)) (Finset.filter_subset _ _)
    (by intro x hx y hy; rw [Finset.mem_filter] at hx hy; omega)
  have h1 := hclass (U.filter (fun x => ¬ ((x.1 : ℕ) + x.2) % 2 = 0)) (Finset.filter_subset _ _)
    (by intro x hx y hy; rw [Finset.mem_filter] at hx hy; omega)
  have hsum := Finset.card_filter_add_card_filter_not (s := U)
    (fun x => ((x.1 : ℕ) + x.2) % 2 = 0)
  omega

/-! ### Strong odd colourings: upper bound -/

lemma strongOdd_of_far {κ : Type*} [DecidableEq κ] (c : Cell p q → κ)
    (h : ∀ x y, x ≠ y → c x = c y → Far x y) : StrongOdd c := by
  intro k
  apply oddIndep_of_far
  intro x hx y hy hne
  rw [Finset.mem_filter] at hx hy
  exact h x y hne (hx.2.trans hy.2.symm)

/-- Colouring for odd `p`: (reflected row, half of the column residue). -/
def colOdd (hp : 0 < p) (hodd : p % 2 = 1) (x : Cell p q) : Fin p × Fin ((p + 1) / 2) :=
  (⟨if ((x.2 : ℕ) / (p + 1)) % 2 = 0 then (x.1 : ℕ) else p - 1 - (x.1 : ℕ), by
      have := x.1.isLt; split_ifs <;> omega⟩,
   ⟨((x.2 : ℕ) % (p + 1)) / 2, by
      have := Nat.mod_lt (x.2 : ℕ) (show 0 < p + 1 by omega); omega⟩)

/-- Colouring for even `p`: (half of the reflected row, column residue). -/
def colEven (hp : 0 < p) (heven : p % 2 = 0) (x : Cell p q) : Fin (p / 2) × Fin (p + 1) :=
  (⟨(if ((x.2 : ℕ) / (p + 1)) % 2 = 0 then (x.1 : ℕ) else p - 1 - (x.1 : ℕ)) / 2, by
      have := x.1.isLt; split_ifs <;> omega⟩,
   ⟨(x.2 : ℕ) % (p + 1), Nat.mod_lt _ (by omega)⟩)

lemma colOdd_strongOdd (hp : 0 < p) (hodd : p % 2 = 1) :
    StrongOdd (colOdd (q := q) hp hodd) := by
  apply strongOdd_of_far
  intro x y hne hc
  simp only [colOdd, Prod.mk.injEq, Fin.mk.injEq] at hc
  obtain ⟨hc1, hc2⟩ := hc
  rw [Ne, cell_eq_iff] at hne
  have hxa := x.1.isLt
  have hya := y.1.isLt
  have hjx := Nat.mod_lt (x.2 : ℕ) (show 0 < p + 1 by omega)
  have hjy := Nat.mod_lt (y.2 : ℕ) (show 0 < p + 1 by omega)
  rcases lt_trichotomy ((x.2 : ℕ) / (p + 1)) ((y.2 : ℕ) / (p + 1)) with h | h | h
  · rcases block_rel h with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> split_ifs at hc1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega
  · have h2 := block_eq h
    rw [h] at hc1
    split_ifs at hc1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega
  · rcases block_rel h with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> split_ifs at hc1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega

lemma colEven_strongOdd (hp : 0 < p) (heven : p % 2 = 0) :
    StrongOdd (colEven (q := q) hp heven) := by
  apply strongOdd_of_far
  intro x y hne hc
  simp only [colEven, Prod.mk.injEq, Fin.mk.injEq] at hc
  obtain ⟨hc1, hc2⟩ := hc
  rw [Ne, cell_eq_iff] at hne
  have hxa := x.1.isLt
  have hya := y.1.isLt
  rcases lt_trichotomy ((x.2 : ℕ) / (p + 1)) ((y.2 : ℕ) / (p + 1)) with h | h | h
  · rcases block_rel h with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> split_ifs at hc1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega
  · have h2 := block_eq h
    rw [h] at hc1
    split_ifs at hc1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega
  · rcases block_rel h with ⟨h1, h2⟩ | ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> split_ifs at hc1 <;>
      refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩ <;> rw [adj_iff, adj_iff] <;>
      have hva := v.1.isLt <;> omega

lemma strongOdd_equiv {κ κ' : Type*} [DecidableEq κ] [DecidableEq κ'] (e : κ ≃ κ')
    {c : Cell p q → κ} (hc : StrongOdd c) : StrongOdd (fun x => e (c x)) := by
  intro k
  have : (Finset.univ.filter (fun x => e (c x) = k)) =
      Finset.univ.filter (fun x => c x = e.symm k) := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact ⟨fun h => by rw [← h, Equiv.symm_apply_apply], fun h => by rw [h, Equiv.apply_symm_apply]⟩
  rw [this]; exact hc _

/-- A strong odd colouring of the `p x q` bishop board with `p(p+1)/2` colours (any `q`). -/
theorem exists_colouring (hp : 2 ≤ p) :
    ∃ c : Cell p q → Fin (p * (p + 1) / 2), StrongOdd c := by
  rcases Nat.mod_two_eq_zero_or_one p with heven | hodd
  · have hcard : p / 2 * (p + 1) = p * (p + 1) / 2 := by
      obtain ⟨m, rfl⟩ : ∃ m, p = 2 * m := ⟨p / 2, by omega⟩
      rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ (by norm_num : 0 < 2),
        Nat.mul_div_cancel_left _ (by norm_num : 0 < 2)]
    exact ⟨_, strongOdd_equiv (finProdFinEquiv.trans (finCongr hcard))
      (colEven_strongOdd (by omega) heven)⟩
  · have hcard : p * ((p + 1) / 2) = p * (p + 1) / 2 := by
      obtain ⟨m, rfl⟩ : ∃ m, p = 2 * m + 1 := ⟨p / 2, by omega⟩
      have : 2 * m + 1 + 1 = 2 * (m + 1) := by ring
      rw [this, Nat.mul_div_cancel_left _ (by norm_num : 0 < 2), Nat.mul_left_comm,
        Nat.mul_div_cancel_left _ (by norm_num : 0 < 2)]
    exact ⟨_, strongOdd_equiv (finProdFinEquiv.trans (finCongr hcard))
      (colOdd_strongOdd (by omega) hodd)⟩

/-- **Strong odd chromatic number** for `2 ≤ p`, `p + 1 ≤ q`: `p(p+1)/2` colours suffice and
are necessary. -/
theorem chi_so (hp : 2 ≤ p) (hq : p + 1 ≤ q) :
    (∃ c : Cell p q → Fin (p * (p + 1) / 2), StrongOdd c) ∧
    ∀ (n : ℕ) (c : Cell p q → Fin n), StrongOdd c → p * (p + 1) / 2 ≤ n := by
  refine ⟨exists_colouring hp, fun n c hc => ?_⟩
  have h := colours_ge (by omega) c hc
  rw [Nat.min_eq_right hq, Fintype.card_fin] at h
  have hev : p * (p + 1) % 2 = 0 := by
    rcases Nat.mod_two_eq_zero_or_one p with h2 | h2
    · rw [Nat.mul_mod, h2]; simp
    · rw [Nat.mul_mod, Nat.add_mod, h2]
  omega

/-! ### The square board (Proposition 20 of the paper), for completeness -/

lemma sq_parity {a b a' b' : ℕ} (hp : 0 < p) (hb : b < p) (_hb' : b' < p) (hlt : a < a')
    (hc : (a * p + b) / 2 = (a' * p + b') / 2) : (a + b) % 2 ≠ (a' + b') % 2 := by
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_lt hlt
  have e : a' * p = a * p + k * p + p := by rw [hk]; ring
  have hkp : (k = 0 ∧ k * p = 0) ∨ p ≤ k * p := by
    rcases Nat.eq_zero_or_pos k with rfl | hk0
    · left; exact ⟨rfl, Nat.zero_mul p⟩
    · right; exact Nat.le_mul_of_pos_left p hk0
  have hev : p % 2 = 0 → (a * p) % 2 = 0 := fun h => by rw [Nat.mul_mod, h]; simp
  omega

lemma sq_index_lt (hp : 0 < p) (x : Cell p p) :
    ((x.1 : ℕ) * p + x.2) / 2 < (p * p + 1) / 2 := by
  have ha := x.1.isLt
  have hb := x.2.isLt
  have h1 : (x.1 : ℕ) * p ≤ (p - 1) * p := Nat.mul_le_mul_right _ (by omega)
  have h2 : (p - 1) * p + p = p * p := by
    obtain ⟨k, rfl⟩ : ∃ k, p = k + 1 := ⟨p - 1, by omega⟩
    simp only [Nat.add_sub_cancel]; ring
  omega

/-- On the square board `⌈p²/2⌉` colours suffice. -/
theorem exists_colouring_square (hp : 0 < p) :
    ∃ c : Cell p p → Fin ((p * p + 1) / 2), StrongOdd c := by
  refine ⟨fun x => ⟨((x.1 : ℕ) * p + x.2) / 2, sq_index_lt hp x⟩, ?_⟩
  apply strongOdd_of_far
  intro x y hne hc
  simp only [Fin.mk.injEq] at hc
  rw [Ne, cell_eq_iff] at hne
  have hxb := x.2.isLt
  have hyb := y.2.isLt
  have hpar : ((x.1 : ℕ) + x.2) % 2 ≠ ((y.1 : ℕ) + y.2) % 2 := by
    rcases lt_trichotomy (x.1 : ℕ) y.1 with h | h | h
    · exact sq_parity hp hxb hyb h hc
    · rw [h] at hc; omega
    · exact (sq_parity hp hyb hxb h hc.symm).symm
  refine ⟨by rw [adj_iff]; omega, fun v => ?_⟩
  rw [adj_iff, adj_iff]; omega

/-- **Strong odd chromatic number** of the square board: exactly `⌈p²/2⌉`. -/
theorem chi_so_square (hp : 0 < p) :
    (∃ c : Cell p p → Fin ((p * p + 1) / 2), StrongOdd c) ∧
    ∀ (n : ℕ) (c : Cell p p → Fin n), StrongOdd c → (p * p + 1) / 2 ≤ n := by
  refine ⟨exists_colouring_square hp, fun n c hc => ?_⟩
  have h := colours_ge (le_refl p) c hc
  rw [Nat.min_eq_left (Nat.le_succ p), Fintype.card_fin] at h
  exact h

end BishopPQ

#print axioms BishopPQ.alpha_od
#print axioms BishopPQ.chi_so
#print axioms BishopPQ.chi_so_square
