import Mathlib

open Real Filter Topology

namespace PA

-- @@core

/-- The expression inside the inner limit, as a function of `r`, for a fixed `x`. -/
noncomputable def inner (x r : ℝ) : ℝ :=
  ((x + 1) ^ (r + 1) - x ^ (r + 1)) ^ (1 / r)

/-- g(x) = lim_{r → 0} ((x+1)^{r+1} - x^{r+1})^{1/r}, taken over r ≠ 0. -/
noncomputable def g (x : ℝ) : ℝ :=
  limUnder (𝓝[≠] (0 : ℝ)) (fun r => inner x r)

/-- All template parameters (g, x, r) only rename variable letters, so the domain is trivial. -/
def Dom : Prop := True

/-- Template key: e. -/
noncomputable abbrev answer : ℝ := Real.exp 1

theorem statement (h : Dom) :
    (∀ x : ℝ, 0 < x → ∃ L : ℝ, Tendsto (fun r => inner x r) (𝓝[≠] (0 : ℝ)) (𝓝 L)) ∧
    Tendsto (fun x => g x / x) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom := trivial

end PA
