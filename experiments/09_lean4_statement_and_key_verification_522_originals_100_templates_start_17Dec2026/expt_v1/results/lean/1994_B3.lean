import Mathlib

namespace PA

-- @@core
def Admissible (f : ℝ → ℝ) : Prop :=
  (∀ x, 0 < f x) ∧ Differentiable ℝ f ∧ (∀ x, f x < deriv f x)

def exponents : Set ℝ :=
  {k | ∀ f : ℝ → ℝ, Admissible f →
    ∃ N : ℝ, ∀ x : ℝ, N < x → Real.exp (k * x) < f x}

noncomputable abbrev answer : ℝ := 1

theorem statement : IsLUB exponents answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, Admissible f := by
  refine ⟨fun x => Real.exp (2 * x), ?_⟩
  have hd (x : ℝ) :
      HasDerivAt (fun y : ℝ => Real.exp (2 * y)) (Real.exp (2 * x) * 2) x := by
    simpa using ((hasDerivAt_id x).const_mul 2).exp
  refine ⟨fun x => Real.exp_pos _, fun x => (hd x).differentiableAt, ?_⟩
  intro x
  rw [(hd x).deriv]
  nlinarith [Real.exp_pos (2 * x)]

end PA
