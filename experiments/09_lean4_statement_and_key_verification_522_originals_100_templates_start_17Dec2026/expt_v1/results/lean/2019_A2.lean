import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.pi / 2

-- A = (0,0), B = (L,0), C = (x,y), with L,y positive.
noncomputable def sideA (L x y : ℝ) : ℝ :=
  Real.sqrt ((L - x) ^ 2 + y ^ 2)

noncomputable def sideB (x y : ℝ) : ℝ :=
  Real.sqrt (x ^ 2 + y ^ 2)

noncomputable def incenter (L x y : ℝ) : ℝ × ℝ :=
  ((L * sideB x y + L * x) / (sideA L x y + sideB x y + L),
   L * y / (sideA L x y + sideB x y + L))

noncomputable def centroid (L x y : ℝ) : ℝ × ℝ :=
  ((L + x) / 3, y / 3)

noncomputable def angleA (x y : ℝ) : ℝ :=
  Real.arccos (x / sideB x y)

noncomputable def angleB (L x y : ℝ) : ℝ :=
  Real.arccos ((L - x) / sideA L x y)

def admissible (L x y : ℝ) : Prop :=
  0 < L ∧ 0 < y ∧
  (incenter L x y).2 = (centroid L x y).2 ∧
  (incenter L x y).1 ≠ (centroid L x y).1 ∧
  angleB L x y = 2 * Real.arctan (1 / 3)

theorem statement :
    {α : ℝ | ∃ L x y : ℝ, admissible L x y ∧ α = angleA x y} =
      {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ L x y : ℝ, admissible L x y := by
  have hcos : Real.cos (2 * Real.arctan (1 / 3 : ℝ)) = 4 / 5 := by
    rw [Real.cos_two_mul, Real.cos_sq_arctan]
    norm_num
  have hpos : 0 < Real.arctan (1 / 3 : ℝ) :=
    Real.arctan_pos.mpr (by norm_num)
  have hlt := Real.arctan_lt_pi_div_two (1 / 3 : ℝ)
  have hang : Real.arccos (4 / 5 : ℝ) = 2 * Real.arctan (1 / 3 : ℝ) := by
    rw [← hcos, Real.arccos_cos (by linarith) (by linarith)]
  refine ⟨4, 0, 3, ?_⟩
  norm_num [admissible, incenter, centroid, angleB, sideA, sideB,
    show Real.sqrt (25 : ℝ) = 5 by norm_num,
    show Real.sqrt (9 : ℝ) = 3 by norm_num, hang]

end PA
