import Mathlib

open Real

namespace PA

-- @@core

/-- The general expression `x ^ c` (real power), parameterized by the constant `c > 0`. -/
noncomputable abbrev answer (c : ℝ) (x : ℝ) : ℝ := x ^ c

/-- Functions `f : (1,∞) → (1,∞)` (modelled as `ℝ → ℝ` and only looked at on `(1,∞)`)
with the property `x^2 ≤ y ≤ x^3 → f(x)^2 ≤ f(y) ≤ f(x)^3` are exactly the functions
`x ↦ x ^ c` for some `c > 0`. -/
theorem statement :
    ∀ f : ℝ → ℝ,
      ((∀ x : ℝ, 1 < x → 1 < f x) ∧
        (∀ x y : ℝ, 1 < x → 1 < y → x ^ 2 ≤ y → y ≤ x ^ 3 →
          (f x) ^ 2 ≤ f y ∧ f y ≤ (f x) ^ 3)) ↔
      ∃ c : ℝ, 0 < c ∧ ∀ x : ℝ, 1 < x → f x = answer c x := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ f : ℝ → ℝ,
      (∀ x : ℝ, 1 < x → 1 < f x) ∧
        (∀ x y : ℝ, 1 < x → 1 < y → x ^ 2 ≤ y → y ≤ x ^ 3 →
          (f x) ^ 2 ≤ f y ∧ f y ≤ (f x) ^ 3) :=
  ⟨fun x => x, fun _ hx => hx, fun _ _ _ _ h1 h2 => ⟨h1, h2⟩⟩

end PA
