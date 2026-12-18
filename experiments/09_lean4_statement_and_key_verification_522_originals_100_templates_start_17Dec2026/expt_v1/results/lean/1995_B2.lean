import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ → ℝ → Prop :=
  fun a b c => b ^ 2 = a ^ 2 + c ^ 2

noncomputable def ellipsePerimeter (a b : ℝ) : ℝ :=
  ∫ t in (0 : ℝ)..(2 * Real.pi),
    Real.sqrt ((a * Real.sin t) ^ 2 + (b * Real.cos t) ^ 2)

noncomputable def periodLength (a c : ℝ) : ℝ :=
  ∫ x in (0 : ℝ)..(2 * Real.pi * a),
    Real.sqrt (1 + ((c / a) * Real.cos (x / a)) ^ 2)

-- One revolution without slipping means equal traversed arc lengths.
theorem statement (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) :
    ellipsePerimeter a b = periodLength a c ↔ answer a b c := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c : ℝ, 0 < a ∧ 0 < b := by
  exact ⟨1, 1, 1, by norm_num, by norm_num⟩

end PA
