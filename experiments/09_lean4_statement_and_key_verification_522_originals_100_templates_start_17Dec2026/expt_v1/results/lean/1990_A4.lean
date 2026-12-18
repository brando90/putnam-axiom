import Mathlib

namespace PA

-- @@core
abbrev Plane := EuclideanSpace ℝ (Fin 2)

noncomputable abbrev answer : ℕ := 3

def CanRemoveAll (n : ℕ) : Prop :=
  ∃ centers : Fin n → Plane,
    ∀ p : Plane, ∃ i : Fin n, Irrational (dist p (centers i))

theorem statement : IsLeast {n : ℕ | CanRemoveAll n} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
