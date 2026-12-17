import Mathlib
open Polynomial

namespace PA

-- @@core
/-- Domain: the two roots of the divisor are distinct (the letters `a`, `b` are
rename-only in the generator; mathematically they are arbitrary distinct field elements). -/
def Dom {K : Type*} [Field K] (a b : K) : Prop := a ≠ b

/-- The key: remainder of `f` on division by `(x - a)^2 (x - b)`. -/
noncomputable abbrev answer {K : Type*} [Field K] (a b : K) (f : K[X]) : K[X] :=
  C (f.eval a) + C ((f.eval b - f.eval a) / (b - a) ^ 2) * (X - C a) ^ 2
    - C ((derivative f).eval a / (b - a)) * (X - C a) * (X - C b)

theorem statement {K : Type*} [Field K] (a b : K) (h : Dom a b) :
    ∀ f : K[X], f %ₘ ((X - C a) ^ 2 * (X - C b)) = answer a b f := by sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℝ, Dom a b := ⟨0, 1, by norm_num [Dom]⟩

end PA
