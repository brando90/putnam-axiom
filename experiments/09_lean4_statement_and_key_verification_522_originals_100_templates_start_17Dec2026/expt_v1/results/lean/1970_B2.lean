import Mathlib

open MeasureTheory
open scoped Interval

namespace PA

-- @@core
noncomputable abbrev answer : ℤ := 83

def validTimes (t₁ t₂ : ℝ) : Prop :=
  ∀ p : Polynomial ℝ, p.natDegree ≤ 3 →
    (1 / 6 : ℝ) * (∫ t in (9 : ℝ)..15, p.eval t) =
      (p.eval t₁ + p.eval t₂) / 2

noncomputable def hourMinuteSum (t : ℝ) : ℤ :=
  let m : ℤ := ⌊60 * t + (1 / 2 : ℝ)⌋
  m / 60 + m % 60

theorem statement :
    {s : ℤ | ∃ t₁ t₂ : ℝ,
      validTimes t₁ t₂ ∧
      s = hourMinuteSum t₁ + hourMinuteSum t₂} =
    {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
