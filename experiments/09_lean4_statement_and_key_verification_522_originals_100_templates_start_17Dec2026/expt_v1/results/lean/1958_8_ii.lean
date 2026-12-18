import Mathlib

namespace PA

-- @@core

abbrev Point := ℝ × ℝ

def onLine (P Q R : Point) : Prop :=
  (Q.1 - P.1) * (R.2 - P.2) =
    (Q.2 - P.2) * (R.1 - P.1)

noncomputable def angle (P Q R : Point) : ℝ :=
  Real.arccos
    (((P.1 - Q.1) * (R.1 - Q.1) +
       (P.2 - Q.2) * (R.2 - Q.2)) /
      (Real.sqrt ((P.1 - Q.1)^2 + (P.2 - Q.2)^2) *
       Real.sqrt ((R.1 - Q.1)^2 + (R.2 - Q.2)^2)))

-- H = (0,0), A = (0,a), B = (-b,0), C = (c,0), D = (0,d).
-- Positivity makes B and C acute; b*c < a^2 makes A acute.
def Configuration (a b c d : ℝ) (E F : Point) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧ b * c < a^2 ∧
  0 ≤ d ∧ d ≤ a ∧
  onLine (0, a) (c, 0) E ∧
  onLine (-b, 0) (0, d) E ∧
  onLine (0, a) (-b, 0) F ∧
  onLine (c, 0) (0, d) F

noncomputable abbrev answer : ℝ := 0

theorem statement :
    ∀ (a b c d : ℝ) (E F : Point),
      Configuration a b c d E F →
      |angle (0, a) (0, 0) E - angle (0, a) (0, 0) F| = answer := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ (a b c d : ℝ) (E F : Point),
      Configuration a b c d E F := by
  refine ⟨3, 1, 1, 1, (1 / 2, 3 / 2), (-1 / 2, 3 / 2), ?_⟩
  norm_num [Configuration, onLine]

end PA
