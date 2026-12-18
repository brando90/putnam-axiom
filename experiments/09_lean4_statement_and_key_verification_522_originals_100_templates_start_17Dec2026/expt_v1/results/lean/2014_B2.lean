import Mathlib
open MeasureTheory
namespace PA
-- @@core
noncomputable abbrev answer : ℝ := Real.log (4 / 3)

theorem statement :
    IsGreatest
      {s : ℝ | ∃ f : ℝ → ℝ, IntervalIntegrable f volume 1 3 ∧
        (∀ x ∈ Set.Icc (1:ℝ) 3, -1 ≤ f x ∧ f x ≤ 1) ∧
        (∫ x in (1:ℝ)..3, f x) = 0 ∧
        s = ∫ x in (1:ℝ)..3, f x / x}
      answer := by sorry
-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, IntervalIntegrable f volume 1 3 ∧
    (∀ x ∈ Set.Icc (1:ℝ) 3, -1 ≤ f x ∧ f x ≤ 1) ∧
    (∫ x in (1:ℝ)..3, f x) = 0 := by
  refine ⟨fun _ => 0, intervalIntegrable_const, ?_, ?_⟩
  · intro x _; norm_num
  · simp
end PA
