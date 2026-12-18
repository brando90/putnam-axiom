import Mathlib

open Classical

namespace PA

-- @@core
/-- Reference key: the difference `∑ w_r^2 - ∑ l_r^2`. -/
noncomputable abbrev answer : ℤ := 0

/-- Wins of player `r`: number of `j` with `beats r j`. -/
noncomputable def wins {n : ℕ} (beats : Fin n → Fin n → Prop) (r : Fin n) : ℕ :=
  (Finset.univ.filter (fun j => beats r j)).card

/-- Losses of player `r`: number of `j` with `beats j r`. -/
noncomputable def losses {n : ℕ} (beats : Fin n → Fin n → Prop) (r : Fin n) : ℕ :=
  (Finset.univ.filter (fun j => beats j r)).card

theorem statement (n : ℕ) (hn : 1 < n) (beats : Fin n → Fin n → Prop)
    (hirr : ∀ i, ¬ beats i i)
    (htour : ∀ i j, i ≠ j → (beats i j ↔ ¬ beats j i)) :
    (∑ r, ((wins beats r : ℤ)) ^ 2) - (∑ r, ((losses beats r : ℤ)) ^ 2) = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (beats : Fin n → Fin n → Prop),
    1 < n ∧ (∀ i, ¬ beats i i) ∧ (∀ i j, i ≠ j → (beats i j ↔ ¬ beats j i)) :=
  ⟨2, fun i j => i < j, by norm_num, fun i => lt_irrefl i,
    fun i j h => ⟨fun h1 h2 => lt_asymm h1 h2,
      fun h1 => lt_of_le_of_ne (not_lt.mp h1) h⟩⟩

end PA
