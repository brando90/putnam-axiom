import Mathlib
open Polynomial

namespace PA

-- @@core
/-- Stored key: R(x) = f(a) + (f(b)-f(a))/(b-a)^2 (x-a)^2 - f'(a)/(b-a) (x-a)(x-b). -/
noncomputable abbrev answer (f : Polynomial ℝ) (a b : ℝ) : Polynomial ℝ :=
  C (f.eval a) + C ((f.eval b - f.eval a) / (b - a) ^ 2) * (X - C a) ^ 2
    - C ((derivative f).eval a / (b - a)) * (X - C a) * (X - C b)

theorem statement (f : Polynomial ℝ) (a b : ℝ) (hab : a ≠ b) :
    f %ₘ ((X - C a) ^ 2 * (X - C b)) = answer f a b := by sorry

-- @@nonvac
theorem nonvacuity : ∃ (_f : Polynomial ℝ) (a b : ℝ), a ≠ b :=
  ⟨0, 0, 1, by norm_num⟩

end PA
