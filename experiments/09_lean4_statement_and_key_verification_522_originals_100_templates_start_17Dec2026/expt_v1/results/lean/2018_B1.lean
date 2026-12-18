import Mathlib

open scoped BigOperators

namespace PA

-- @@core
def P : Finset (ℤ × ℤ) :=
  (Finset.Icc 0 2).product (Finset.Icc 0 100)

def admissible (v : ℤ × ℤ) : Prop :=
  v ∈ P ∧ ∃ S T : Finset (ℤ × ℤ),
    Disjoint S T ∧ S ∪ T = P.erase v ∧
    S.card = T.card ∧
    (∑ w ∈ S, w.1) = (∑ w ∈ T, w.1) ∧
    (∑ w ∈ S, w.2) = (∑ w ∈ T, w.2)

noncomputable abbrev answer : ℤ := 2601

theorem statement :
    {v : ℤ × ℤ | admissible v}.Finite ∧
    (∑ᶠ v : {v : ℤ × ℤ // admissible v}, (v.val.1 + v.val.2)) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
