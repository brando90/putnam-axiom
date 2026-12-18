import Mathlib

open Set Polynomial

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 5 / 6

def Admissible (P : Polynomial ℝ) : Prop :=
  P.natDegree = 3 ∧ ∃ r ∈ Set.Icc (0 : ℝ) 1, P.eval r = 0

noncomputable def maxAbs (P : Polynomial ℝ) : ℝ :=
  sSup ((fun x : ℝ => |P.eval x|) '' Set.Icc (0 : ℝ) 1)

theorem statement :
    IsLeast
      {C : ℝ | ∀ P : Polynomial ℝ, Admissible P →
        (∫ x in (0 : ℝ)..1, |P.eval x|) ≤ C * maxAbs P}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ P : Polynomial ℝ, Admissible P := by
  refine ⟨X ^ 3, ?_⟩
  constructor
  · simp
  · refine ⟨0, ?_, ?_⟩
    · norm_num
    · simp

end PA
