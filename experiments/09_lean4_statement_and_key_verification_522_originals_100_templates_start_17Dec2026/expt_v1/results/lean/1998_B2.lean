import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (a b : ℝ) : ℝ :=
  Real.sqrt (2 * a ^ 2 + 2 * b ^ 2)

-- Vertices: A = (a,b), B = (x,0), C = (t,t).
def nondegenerate (a b x t : ℝ) : Prop :=
  (x - a) * (t - b) + b * (t - a) ≠ 0

noncomputable def perimeter (a b x t : ℝ) : ℝ :=
  Real.sqrt ((a - x) ^ 2 + b ^ 2) +
  Real.sqrt ((x - t) ^ 2 + t ^ 2) +
  Real.sqrt ((a - t) ^ 2 + (b - t) ^ 2)

theorem statement (a b : ℝ) (hb : 0 < b) (hba : b < a) :
    IsLeast {p : ℝ | ∃ x t : ℝ,
      nondegenerate a b x t ∧ p = perimeter a b x t}
      (answer a b) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℝ, 0 < b ∧ b < a := by
  exact ⟨2, 1, by norm_num, by norm_num⟩

theorem admissible_triangle : nondegenerate 2 1 1 1 := by
  norm_num [nondegenerate]

end PA
