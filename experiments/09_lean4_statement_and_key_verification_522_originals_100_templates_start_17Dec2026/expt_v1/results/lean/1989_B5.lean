import Mathlib

namespace PA

-- @@core

/-- Signed area (orientation) of the triangle `P Q R`; positive iff counterclockwise. -/
def cross (P Q R : ℝ × ℝ) : ℝ :=
  (Q.1 - P.1) * (R.2 - P.2) - (Q.2 - P.2) * (R.1 - P.1)

/-- Euclidean distance in the plane. -/
noncomputable def edist (P Q : ℝ × ℝ) : ℝ :=
  Real.sqrt ((P.1 - Q.1) ^ 2 + (P.2 - Q.2) ^ 2)

/-- `A B C D` is a trapezoid inscribed in the unit circle (center `O = (0,0)`), vertices in
counterclockwise order, `AB ∥ CD`, and `E` is the intersection point of the diagonals. -/
def IsConfig (A B C D E : ℝ × ℝ) : Prop :=
  A.1 ^ 2 + A.2 ^ 2 = 1 ∧ B.1 ^ 2 + B.2 ^ 2 = 1 ∧
  C.1 ^ 2 + C.2 ^ 2 = 1 ∧ D.1 ^ 2 + D.2 ^ 2 = 1 ∧
  0 < cross A B C ∧ 0 < cross B C D ∧ 0 < cross C D A ∧ 0 < cross D A B ∧
  (B.1 - A.1) * (D.2 - C.2) - (B.2 - A.2) * (D.1 - C.1) = 0 ∧
  (∃ t u : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ 0 ≤ u ∧ u ≤ 1 ∧
    E.1 = A.1 + t * (C.1 - A.1) ∧ E.2 = A.2 + t * (C.2 - A.2) ∧
    E.1 = B.1 + u * (D.1 - B.1) ∧ E.2 = B.2 + u * (D.2 - B.2))

noncomputable abbrev answer : ℝ := 2

theorem statement :
    IsLUB {r : ℝ | ∃ A B C D E : ℝ × ℝ, IsConfig A B C D E ∧ edist (0, 0) E ≠ 0 ∧
      r = (edist A B - edist C D) / edist (0, 0) E} answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ A B C D E : ℝ × ℝ, IsConfig A B C D E ∧ edist (0, 0) E ≠ 0 := by
  refine ⟨(3/5, -4/5), (3/5, 4/5), (-4/5, 3/5), (-4/5, -3/5), (-1/5, 0), ?_, ?_⟩
  · refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · simp only [cross]; norm_num
    · simp only [cross]; norm_num
    · simp only [cross]; norm_num
    · simp only [cross]; norm_num
    · norm_num
    · exact ⟨4/7, 4/7, by norm_num, by norm_num, by norm_num, by norm_num,
        by norm_num, by norm_num, by norm_num, by norm_num⟩
  · simp only [edist]
    exact (Real.sqrt_pos.mpr (by norm_num)).ne'

end PA
