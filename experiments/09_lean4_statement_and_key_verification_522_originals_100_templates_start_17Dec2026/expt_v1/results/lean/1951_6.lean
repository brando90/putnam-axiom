import Mathlib

namespace PA

-- @@core
def OnParabola (a : ℝ) (P : ℝ × ℝ) : Prop :=
  4 * a * P.2 = P.1 ^ 2

def IsNormalChordAt (a : ℝ) (P Q : ℝ × ℝ) : Prop :=
  OnParabola a P ∧ OnParabola a Q ∧ P ≠ Q ∧
    (Q.1 - P.1) + (Q.2 - P.2) *
      deriv (fun x : ℝ => x ^ 2 / (4 * a)) P.1 = 0

noncomputable def chordLine (P Q : ℝ × ℝ) (x : ℝ) : ℝ :=
  P.2 + ((Q.2 - P.2) / (Q.1 - P.1)) * (x - P.1)

noncomputable def segmentArea (a : ℝ) (P Q : ℝ × ℝ) : ℝ :=
  ∫ x in (min P.1 Q.1)..(max P.1 Q.1),
    |chordLine P Q x - x ^ 2 / (4 * a)|

noncomputable abbrev answer : ℝ → ℝ × ℝ :=
  fun a => (-2 * a, a)

theorem statement (a : ℝ) (ha : a > 0) :
    {P : ℝ × ℝ | P.1 < 0 ∧
      ∃ Q : ℝ × ℝ, IsNormalChordAt a P Q ∧
        IsLeast
          {A : ℝ | ∃ P' Q' : ℝ × ℝ,
            IsNormalChordAt a P' Q' ∧ A = segmentArea a P' Q'}
          (segmentArea a P Q)} = {answer a} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a : ℝ, a > 0 :=
  ⟨1, zero_lt_one⟩

end PA
