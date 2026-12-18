import Mathlib

open MeasureTheory

namespace PA

-- @@core
/-- Defining polynomial of the claimed envelope `2xy = z^2 + a^2`, written as `F_a = 0`. -/
noncomputable abbrev answer : ℝ → (ℝ × ℝ × ℝ → ℝ) :=
  fun a p => 2 * p.1 * p.2.1 - p.2.2 ^ 2 - a ^ 2

/-- The plane `α x + β y + γ z = c` (with `c ≠ 0`, i.e. not through the apex) cuts off from the
solid cone `z^2 ≤ 2xy` a region (the part between apex and plane) of volume `π a^3 / 3`
iff it is a tangent plane of the surface `answer a = 0`. -/
theorem statement (a : ℝ) (ha : 0 < a) (α β γ c : ℝ) (hc : c ≠ 0) :
    volume {q : ℝ × ℝ × ℝ | q.2.2 ^ 2 ≤ 2 * q.1 * q.2.1 ∧
        0 ≤ (α * q.1 + β * q.2.1 + γ * q.2.2) / c ∧
        (α * q.1 + β * q.2.1 + γ * q.2.2) / c ≤ 1}
      = ENNReal.ofReal (Real.pi * a ^ 3 / 3) ↔
    ∃ p : ℝ × ℝ × ℝ, answer a p = 0 ∧ α * p.1 + β * p.2.1 + γ * p.2.2 = c ∧
      fderiv ℝ (answer a) p ≠ 0 ∧
      ∃ l : ℝ, ∀ q : ℝ × ℝ × ℝ,
        α * q.1 + β * q.2.1 + γ * q.2.2 = l * fderiv ℝ (answer a) p q := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (a α β γ c : ℝ), 0 < a ∧ c ≠ 0 :=
  ⟨1, 0, 0, 0, 1, one_pos, one_ne_zero⟩

end PA
