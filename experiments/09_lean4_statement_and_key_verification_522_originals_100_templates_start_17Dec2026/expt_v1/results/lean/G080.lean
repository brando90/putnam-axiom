import Mathlib

open Classical

namespace PA

-- @@core
/-- The set 𝒫 = {(a,b) ∈ ℤ² | 0 ≤ a ≤ 2, 0 ≤ b ≤ 100}. -/
def P : Finset (ℤ × ℤ) := Finset.Icc (0 : ℤ) 2 ×ˢ Finset.Icc (0 : ℤ) 100

/-- `P \ {v}` can be split into two parts with the same size and the same vector sum.
The parts are `S` and its complement in `P.erase v`. -/
def Good (v : ℤ × ℤ) : Prop :=
  ∃ S ⊆ P.erase v, S.card = ((P.erase v) \ S).card ∧
    (∑ x ∈ S, x) = ∑ x ∈ (P.erase v) \ S, x

/-- Every template parameter (a, b, v) only renames a letter. -/
abbrev Dom : Prop := True

noncomputable abbrev answer : ℤ := 2601

/-- The sum of both coordinates over all good vectors v ∈ 𝒫. -/
theorem statement (h : Dom) :
    (∑ v ∈ P.filter Good, (v.1 + v.2)) = answer := by sorry

-- @@nonvac
example : True := trivial

end PA
