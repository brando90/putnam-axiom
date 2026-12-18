import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (i : ℝ) : ℝ :=
  (1 + i) * (2 + i) / i ^ 3

noncomputable def balance (i A : ℝ) : ℕ → ℝ
  | 0 => A
  | n + 1 => (1 + i) * balance i A n - ((n : ℝ) + 1) ^ 2

theorem statement (i : ℝ) (hi : 0 < i) :
    IsLeast {A : ℝ | ∀ n : ℕ, 0 ≤ balance i A n} (answer i) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ i : ℝ, 0 < i := by
  exact ⟨1, by norm_num⟩

end PA
