import Mathlib

open Real

namespace PA

-- @@core
/-- Reference key: the magnitude of the mutual attraction (along the line of centers). -/
noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ → ℝ :=
  fun G m a b => G * m ^ 2 / (2 * a ^ 2 * b) * (Real.sqrt (4 * a ^ 2 + b ^ 2) - b)

/-- Rods placed along `y = 0` and `y = b`, both for `x ∈ [0, 2a]`, linear density `m/(2a)`.
The component of the force along the line of centers (the `y`-direction) is the double
integral of `G (m/(2a))^2 * b / ((x - y)^2 + b^2)^(3/2)`; the transverse component vanishes
by symmetry. -/
theorem statement (G m a b : ℝ) (hG : 0 < G) (hm : 0 < m) (ha : 0 < a) (hb : 0 < b) :
    (∫ x in (0:ℝ)..(2 * a), ∫ y in (0:ℝ)..(2 * a),
        G * (m / (2 * a)) ^ 2 * (b / ((x - y) ^ 2 + b ^ 2) ^ ((3:ℝ) / 2)))
      = answer G m a b := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ G m a b : ℝ, 0 < G ∧ 0 < m ∧ 0 < a ∧ 0 < b :=
  ⟨1, 1, 1, 1, one_pos, one_pos, one_pos, one_pos⟩

end PA
