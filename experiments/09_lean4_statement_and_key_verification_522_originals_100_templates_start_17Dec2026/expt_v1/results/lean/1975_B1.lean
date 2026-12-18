import Mathlib

namespace PA

-- @@core
def H : AddSubgroup (ℤ × ℤ) :=
  AddSubgroup.closure ({(3, 8), (4, -1), (5, 4)} : Set (ℤ × ℤ))

noncomputable abbrev answer : ℤ := 7

theorem statement :
    {a : ℤ | 0 < a ∧ ∃ b : ℤ,
      AddSubgroup.closure ({(1, b), (0, a)} : Set (ℤ × ℤ)) = H} =
    {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
