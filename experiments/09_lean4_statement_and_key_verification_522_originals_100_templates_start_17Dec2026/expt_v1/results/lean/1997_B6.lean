import Mathlib

namespace PA

-- @@core
abbrev Point := EuclideanSpace ℝ (Fin 2)

def triangle : Set Point :=
  {p | 0 ≤ p 0 ∧ 0 ≤ p 1 ∧ 3 * p 0 + 4 * p 1 ≤ 12}

-- Shared cut boundaries are assigned to one of their adjacent parts.
def IsDissection (parts : Fin 4 → Set Point) : Prop :=
  (∀ i, (parts i).Nonempty) ∧
  (∀ i, parts i ⊆ triangle) ∧
  (∀ p ∈ triangle, ∃ i, p ∈ parts i) ∧
  (∀ i j, i ≠ j → Disjoint (parts i) (parts j))

noncomputable def dissectionDiameter (parts : Fin 4 → Set Point) : ℝ :=
  sSup {d : ℝ | ∃ i : Fin 4, ∃ p ∈ parts i, ∃ q ∈ parts i, dist p q = d}

noncomputable abbrev answer : ℝ := 25 / 13

theorem statement :
    IsLeast {d : ℝ | ∃ parts : Fin 4 → Set Point,
      IsDissection parts ∧ dissectionDiameter parts = d} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
