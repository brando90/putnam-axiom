import Mathlib

open Set

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ := fun x =>
  Real.rpow 2 (-(1 : ℝ) / 12) *
    Real.rpow
      (Real.sin (6 * x + Real.pi / 4) /
        (Real.cos (6 * x + Real.pi / 4)) ^ 2)
      ((1 : ℝ) / 6)

def IsSolution (r : ℝ) (f g h : ℝ → ℝ) : Prop :=
  0 < r ∧ f 0 = 1 ∧ g 0 = 1 ∧ h 0 = 1 ∧
    ∀ x ∈ Ioo (-r) r,
      f x * g x ≠ 0 ∧ f x * h x ≠ 0 ∧ g x * h x ≠ 0 ∧
      HasDerivAt f (2 * (f x) ^ 2 * g x * h x + 1 / (g x * h x)) x ∧
      HasDerivAt g (f x * (g x) ^ 2 * h x + 4 / (f x * h x)) x ∧
      HasDerivAt h (3 * f x * g x * (h x) ^ 2 + 1 / (f x * g x)) x

theorem statement (r : ℝ) (f g h : ℝ → ℝ)
    (hsol : IsSolution r f g h) :
    ∃ δ : ℝ, 0 < δ ∧ δ ≤ r ∧
      ∀ x ∈ Ioo (-δ) δ, f x = answer x := by
  sorry

-- @@nonvac
-- I could not complete the real-power derivative and interval-positivity
-- proofs needed to certify the following concrete witness in Lean.
-- Analytic witnesses on |x| < pi/48 are, with t = 6*x + pi/4,
-- S = sqrt(2)*sin(t) and C = sqrt(2)*cos(t):
-- f = S^(1/6)*C^(-1/3), g = S^(2/3)*C^(-1/6),
-- h = S^(1/6)*C^(-1/2), using real powers.

end PA
