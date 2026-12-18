import Mathlib
open Set
namespace PA
-- @@core
noncomputable abbrev answer : ℝ := 1 / Real.exp 1

theorem statement :
    IsGreatest
      {u : ℝ | ∀ f : ℝ → ℝ, ContDiffOn ℝ 1 f (Icc 0 1) → f 0 = 0 → f 1 = 1 →
        u ≤ ∫ x in (0:ℝ)..1, |derivWithin f (Icc 0 1) x - f x|}
      answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, ContDiffOn ℝ 1 f (Icc 0 1) ∧ f 0 = 0 ∧ f 1 = 1 :=
  ⟨id, contDiff_id.contDiffOn, rfl, rfl⟩
end PA
