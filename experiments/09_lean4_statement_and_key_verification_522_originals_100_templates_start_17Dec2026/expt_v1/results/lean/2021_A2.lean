import Mathlib

open Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.exp 1

noncomputable def inner (x r : ℝ) : ℝ :=
  Real.rpow (Real.rpow (x + 1) (r + 1) - Real.rpow x (r + 1)) (1 / r)

theorem statement :
    ∃ g : ℝ → ℝ,
      (∀ x : ℝ, 0 < x →
        Tendsto (fun r : ℝ => inner x r) (𝓝[≠] (0 : ℝ)) (𝓝 (g x))) ∧
      Tendsto (fun x : ℝ => g x / x) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
