import Mathlib

open Real

namespace PA

-- @@core
/-- Stored reference key: `-(π/2) log 2`. -/
noncomputable abbrev answer : ℝ := -(Real.pi / 2) * Real.log 2

/-- The integral `∫₀^{π/2} log (sin x) dx` exists (as a Lebesgue/interval integral; the
singularity at 0 is integrable, so it matches the improper integral) and equals `answer`. -/
theorem statement :
    IntervalIntegrable (fun x : ℝ => Real.log (Real.sin x)) MeasureTheory.volume 0 (Real.pi / 2) ∧
    (∫ x in (0:ℝ)..(Real.pi / 2), Real.log (Real.sin x)) = answer := by
  sorry

-- @@nonvac
-- The statement has no hypotheses, so non-vacuity is trivial.
example : True := trivial

end PA
