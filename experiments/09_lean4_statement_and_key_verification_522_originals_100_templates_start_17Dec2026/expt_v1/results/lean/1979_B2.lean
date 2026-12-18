import Mathlib
open Filter
open scoped Topology

namespace PA

-- @@core
noncomputable abbrev answer (a b : ℝ) : ℝ :=
  (Real.exp 1)⁻¹ *
    Real.rpow (Real.rpow b b / Real.rpow a a) (1 / (b - a))

theorem statement (a b : ℝ) (ha : 0 < a) (hab : a < b) :
    Tendsto
      (fun t : ℝ =>
        Real.rpow
          (∫ x : ℝ in (0)..1, Real.rpow (b * x + a * (1 - x)) t)
          (1 / t))
      (𝓝[≠] (0 : ℝ)) (𝓝 (answer a b)) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℝ, 0 < a ∧ a < b := by
  exact ⟨1, 2, by norm_num⟩

end PA
