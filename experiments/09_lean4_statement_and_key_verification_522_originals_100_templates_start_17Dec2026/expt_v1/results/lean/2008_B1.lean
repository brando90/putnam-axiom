import Mathlib

namespace PA

-- @@core
def RationalPoint (p : ℝ × ℝ) : Prop :=
  ∃ a b : ℚ, p.1 = (a : ℝ) ∧ p.2 = (b : ℝ)

def rationalPointsOnCircle (c : ℝ × ℝ) (r : ℝ) : Set (ℝ × ℝ) :=
  {p | RationalPoint p ∧ (p.1 - c.1)^2 + (p.2 - c.2)^2 = r^2}

noncomputable abbrev answer : ℕ := 2

theorem statement :
    IsGreatest
      {n : ℕ∞ | ∃ (c : ℝ × ℝ) (r : ℝ),
        0 < r ∧ ¬ RationalPoint c ∧
        (rationalPointsOnCircle c r).encard = n}
      (answer : ℕ∞) := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity :
    ∃ (c : ℝ × ℝ) (r : ℝ), 0 < r ∧ ¬ RationalPoint c := by
  refine ⟨(0, Real.sqrt 2), 1, by norm_num, ?_⟩
  rintro ⟨a, b, ha, hb⟩
  exact irrational_sqrt_two.ne_rat b hb

end PA
