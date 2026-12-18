import Mathlib
open scoped BigOperators

namespace PA
-- @@core
noncomputable abbrev answer : ℝ := 3 * Real.sqrt 5

noncomputable def radius : ℝ := Real.sqrt ((5 : ℝ) / 2)

-- Normalize the square to (r,0), (0,r), (-r,0), (0,-r).
-- Positivity places the other vertices in the intervening open arcs.
-- A centrally symmetric quadrilateral on a circle is a rectangle.
def admissible (a b c d : ℝ) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧
  a ^ 2 + b ^ 2 = (5 : ℝ) / 2 ∧
  c ^ 2 + d ^ 2 = (5 : ℝ) / 2 ∧
  2 * (a * d + b * c) = 4

noncomputable def vertices (a b c d : ℝ) : Fin 8 → ℝ × ℝ :=
  ![(radius, 0), (a, b), (0, radius), (-c, d),
    (-radius, 0), (-a, -b), (0, -radius), (c, -d)]

-- Shoelace area; addition in Fin 8 closes the last edge.
noncomputable def octagonArea (a b c d : ℝ) : ℝ :=
  |∑ i : Fin 8,
    ((vertices a b c d i).1 * (vertices a b c d (i + 1)).2 -
     (vertices a b c d i).2 * (vertices a b c d (i + 1)).1)| / 2

theorem statement :
    IsGreatest {A : ℝ | ∃ a b c d : ℝ,
      admissible a b c d ∧ A = octagonArea a b c d} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c d : ℝ, admissible a b c d := by
  refine ⟨Real.sqrt 2, Real.sqrt 2 / 2, Real.sqrt 2, Real.sqrt 2 / 2, ?_⟩
  have hp : 0 < Real.sqrt (2 : ℝ) := Real.sqrt_pos.2 (by norm_num)
  have hs : Real.sqrt (2 : ℝ) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  unfold admissible
  refine ⟨hp, by positivity, hp, by positivity, ?_, ?_, ?_⟩ <;> nlinarith

end PA
