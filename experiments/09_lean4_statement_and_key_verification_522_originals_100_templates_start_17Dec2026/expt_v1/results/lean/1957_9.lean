import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- The iteration map `x ↦ x (2 - A x)`. -/
noncomputable def step (A : ℝ) : ℝ → ℝ := fun x => x * (2 - A * x)

/-- Reference key: sum of the lower and upper bounds on `X₀`, as a function of `A`. -/
noncomputable abbrev answer : ℝ → ℝ := fun A => 2 / A

/-- For every `A > 0`, the set of starting values `X₀` for which `X_k → 1/A` is an
open interval `(L, U)` with `L < U`, and `L + U = answer A`. -/
theorem statement (A : ℝ) (hA : 0 < A) :
    ∃ L U : ℝ, L < U ∧
      {x0 : ℝ | Tendsto (fun k : ℕ => (step A)^[k] x0) atTop (𝓝 (1 / A))} = Set.Ioo L U ∧
      L + U = answer A := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ A : ℝ, 0 < A := ⟨1, one_pos⟩

end PA
