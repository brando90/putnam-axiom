import Mathlib

namespace PA

-- @@core
/-- A lattice point of the plane: both coordinates are integers. -/
def IsLattice (p : EuclideanSpace ℝ (Fin 2)) : Prop :=
  ∃ m n : ℤ, p 0 = (m : ℝ) ∧ p 1 = (n : ℝ)

/-- Achievable values of |AP|/|PE|: lattice triangle ABC whose interior contains exactly
one lattice point P, and E the point where line AP meets side BC. -/
def ratios : Set ℝ :=
  {r | ∃ A B C P E : EuclideanSpace ℝ (Fin 2),
      IsLattice A ∧ IsLattice B ∧ IsLattice C ∧
      {X | X ∈ interior (convexHull ℝ ({A, B, C} : Set (EuclideanSpace ℝ (Fin 2)))) ∧
        IsLattice X} = {P} ∧
      E ∈ segment ℝ B C ∧ (∃ t : ℝ, E = A + t • (P - A)) ∧
      r = dist A P / dist P E}

noncomputable abbrev answer : ℝ := 5

theorem statement : IsGreatest ratios answer := by sorry

-- @@nonvac
example : True := trivial

end PA
