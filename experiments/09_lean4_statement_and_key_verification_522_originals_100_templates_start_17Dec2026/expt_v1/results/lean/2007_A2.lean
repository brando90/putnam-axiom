import Mathlib

open Set MeasureTheory
open scoped ENNReal

namespace PA

-- @@core
noncomputable abbrev answer : ℝ≥0∞ := 4

def admissible (S : Set (ℝ × ℝ)) : Prop :=
  Convex ℝ S ∧
  (∃ p ∈ S, 0 < p.1 ∧ p.1 * p.2 = 1) ∧
  (∃ p ∈ S, p.1 < 0 ∧ p.1 * p.2 = 1) ∧
  (∃ p ∈ S, 0 < p.1 ∧ p.1 * p.2 = -1) ∧
  (∃ p ∈ S, p.1 < 0 ∧ p.1 * p.2 = -1)

theorem statement :
    IsLeast {A : ℝ≥0∞ | ∃ S : Set (ℝ × ℝ), admissible S ∧ volume S = A}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ S : Set (ℝ × ℝ), admissible S := by
  refine ⟨Set.Icc ((-1, -1) : ℝ × ℝ) (1, 1), convex_Icc _ _, ?_, ?_, ?_, ?_⟩
  · exact ⟨(1, 1), by norm_num [Set.mem_Icc, Prod.le_def], by norm_num, by norm_num⟩
  · exact ⟨(-1, -1), by norm_num [Set.mem_Icc, Prod.le_def], by norm_num, by norm_num⟩
  · exact ⟨(1, -1), by norm_num [Set.mem_Icc, Prod.le_def], by norm_num, by norm_num⟩
  · exact ⟨(-1, 1), by norm_num [Set.mem_Icc, Prod.le_def], by norm_num, by norm_num⟩

end PA
