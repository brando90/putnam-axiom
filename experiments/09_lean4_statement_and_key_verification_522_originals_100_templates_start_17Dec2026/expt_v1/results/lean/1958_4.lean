import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable def T {n : ℕ} (a : Fin n → ℂ) (s : ℕ) : ℂ :=
  ∑ J ∈ (Finset.univ : Finset (Fin n)).powersetCard s, ∏ i ∈ J, a i

noncomputable abbrev answer (n s : ℕ) (r : ℝ) : ℝ :=
  r ^ (2 * (s : ℤ) - (n : ℤ))

theorem statement (n s : ℕ) (a : Fin n → ℂ) (r : ℝ)
    (hn : 0 < n) (hs : s ≤ n) (hr : r ≠ 0)
    (ha : ∀ i, ‖a i‖ = r)
    (hden : (n : ℂ) * T a (n - s) ≠ 0) :
    ‖((n : ℂ) * T a s) / ((n : ℂ) * T a (n - s))‖ =
      answer n s r := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (n s : ℕ) (a : Fin n → ℂ) (r : ℝ),
      0 < n ∧ s ≤ n ∧ r ≠ 0 ∧
      (∀ i, ‖a i‖ = r) ∧ (n : ℂ) * T a (n - s) ≠ 0 := by
  refine ⟨1, 1, (fun _ => 1), 1, ?_⟩
  norm_num [T]

end PA
