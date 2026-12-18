import Mathlib

namespace PA

-- @@core

/-- Stored reference key: the ratio of slopes is 4. -/
noncomputable abbrev answer : ℝ := 4

/-- On the curve `y = x^3`, take `P = (x₀, x₀³)` with `x₀ ≠ 0`. The tangent at `P` is
`y = 3x₀²(x - x₀) + x₀³`. The point `Q` is a second intersection, with abscissa `q ≠ x₀`.
The slope at `Q` is `3q²` and the slope at `P` is `3x₀²`.
The statement has two parts:
(1) such a `Q` always exists;
(2) `answer` is the unique `n` with `slope(Q) = n * slope(P)` for every such `P` and `Q`. -/
theorem statement :
    (∀ x₀ : ℝ, x₀ ≠ 0 → ∃ q : ℝ, q ≠ x₀ ∧ q ^ 3 = 3 * x₀ ^ 2 * (q - x₀) + x₀ ^ 3) ∧
    {n : ℝ | ∀ x₀ q : ℝ, x₀ ≠ 0 → q ≠ x₀ → q ^ 3 = 3 * x₀ ^ 2 * (q - x₀) + x₀ ^ 3 →
        3 * q ^ 2 = n * (3 * x₀ ^ 2)} = {answer} := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ x₀ q : ℝ, x₀ ≠ 0 ∧ q ≠ x₀ ∧ q ^ 3 = 3 * x₀ ^ 2 * (q - x₀) + x₀ ^ 3 :=
  ⟨1, -2, by norm_num, by norm_num, by norm_num⟩

end PA
