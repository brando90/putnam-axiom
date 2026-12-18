import Mathlib

namespace PA

-- @@core

/-- Coordinates: O at the origin, OX, OY, OZ are the coordinate axes, C = (0,0,c),
U = (u,0,0), V = (0,v,0), P = (x,y,z). `P` is in the locus if some choice of U and V
makes PU, PV, PC non-degenerate (P ≠ U, P ≠ V, P ≠ C) and pairwise orthogonal. -/
def IsLocusPt (c x y z : ℝ) : Prop :=
  ∃ u v : ℝ,
    ¬ (u - x = 0 ∧ -y = 0 ∧ -z = 0) ∧
    ¬ (-x = 0 ∧ v - y = 0 ∧ -z = 0) ∧
    ¬ (-x = 0 ∧ -y = 0 ∧ c - z = 0) ∧
    (u - x) * (-x) + (-y) * (v - y) + (-z) * (-z) = 0 ∧
    (u - x) * (-x) + (-y) * (-y) + (-z) * (c - z) = 0 ∧
    (-x) * (-x) + (v - y) * (-y) + (-z) * (c - z) = 0

def locus (c : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {p | IsLocusPt c p.1 p.2.1 p.2.2}

/-- Stored key: the sphere x^2 + y^2 + (z - c)^2 = c^2. -/
noncomputable abbrev answer (c : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {p | p.1 ^ 2 + p.2.1 ^ 2 + (p.2.2 - c) ^ 2 = c ^ 2}

theorem statement : ∀ c : ℝ, c ≠ 0 → locus c = answer c := by sorry

-- @@nonvac

theorem nonvacuity : ∃ c : ℝ, c ≠ 0 := ⟨1, one_ne_zero⟩

end PA
