import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (a b : ℝ) : ℝ := |Real.log (a / b)|

def admissible (a b c : ℝ) : Prop :=
  ∀ u : ℝ, 0 < |u| → |u| ≤ c →
    ∀ x : ℝ, 0 < x → x < 1 →
      a ^ x * b ^ (1 - x) ≤
        a * (Real.sinh (u * x) / Real.sinh u) +
        b * (Real.sinh (u * (1 - x)) / Real.sinh u)

theorem statement (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    IsGreatest {c : ℝ | admissible a b c} (answer a b) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℝ, 0 < a ∧ 0 < b := by
  exact ⟨2, 1, by norm_num, by norm_num⟩

end PA
