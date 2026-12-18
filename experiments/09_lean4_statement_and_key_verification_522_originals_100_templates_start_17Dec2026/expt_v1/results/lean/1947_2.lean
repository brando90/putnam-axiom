import Mathlib

namespace PA

-- @@core
/-- Stored key `f(1)^{x^2}`, as a function of `c = f 1` and `x` (real rpow). -/
noncomputable abbrev answer : ℝ → ℝ → ℝ := fun c x => c ^ (x ^ 2)

/-- Full characterization: a continuous real function satisfies the functional equation
iff it is the zero function (the degenerate case the source solution itself flags), or
`f 1 > 0` and `f x = f(1)^(x^2)` for all real `x`. -/
theorem statement (f : ℝ → ℝ) (hf : Continuous f) :
    (∀ x y : ℝ, f (Real.sqrt (x ^ 2 + y ^ 2)) = f x * f y) ↔
      (f = 0 ∨ (0 < f 1 ∧ ∀ x : ℝ, f x = answer (f 1) x)) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, Continuous f :=
  ⟨fun _ => 0, continuous_const⟩

end PA
