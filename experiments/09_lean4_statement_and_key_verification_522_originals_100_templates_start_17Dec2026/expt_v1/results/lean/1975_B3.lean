import Mathlib
open Finset

namespace PA

-- @@core
/-- k-th elementary symmetric function of a₁,…,aₙ: sum over k-element subsets of products. -/
noncomputable def esymmFn (k n : ℕ) (a : Fin n → ℝ) : ℝ :=
  ∑ t ∈ (Finset.univ : Finset (Fin n)).powersetCard k, ∏ i ∈ t, a i

noncomputable abbrev answer (k : ℕ) : ℝ := 1 / (Nat.factorial k : ℝ)

theorem statement (k : ℕ) :
    IsLUB {r : ℝ | ∃ n : ℕ, k ≤ n ∧ ∃ a : Fin n → ℝ, (∀ i, 0 < a i) ∧
      r = esymmFn k n a / (∑ i, a i) ^ k} (answer k) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (k n : ℕ) (a : Fin n → ℝ), k ≤ n ∧ ∀ i, 0 < a i :=
  ⟨1, 1, fun _ => 1, le_refl _, fun _ => one_pos⟩

end PA
