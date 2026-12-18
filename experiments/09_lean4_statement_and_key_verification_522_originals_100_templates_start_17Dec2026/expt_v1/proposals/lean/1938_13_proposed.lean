import Mathlib

open Real

namespace PA

-- @@core

/-- h = 1/√(A²+B²+C²) -/
noncomputable def hh (A B C : ℝ) : ℝ := 1 / Real.sqrt (A ^ 2 + B ^ 2 + C ^ 2)

/-- m = √(a²A²+b²B²+c²C²) -/
noncomputable def mm (A B C a b c : ℝ) : ℝ :=
  Real.sqrt (a ^ 2 * A ^ 2 + b ^ 2 * B ^ 2 + c ^ 2 * C ^ 2)

/-- Proposed key: (distance, condition for lying outside), with the distance `h * max 0 (1 - m)`. -/
noncomputable abbrev answer (A B C a b c : ℝ) : ℝ × Prop :=
  (hh A B C * max 0 (1 - mm A B C a b c), mm A B C a b c < 1)

/-- Points of the plane `Ax+By+Cz+1=0`. -/
def plane (A B C : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {p | A * p.1 + B * p.2.1 + C * p.2.2 + 1 = 0}

/-- Points of the ellipsoid `x²/a²+y²/b²+z²/c²=1`. -/
noncomputable def ellipsoid (a b c : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {q | q.1 ^ 2 / a ^ 2 + q.2.1 ^ 2 / b ^ 2 + q.2.2 ^ 2 / c ^ 2 = 1}

/-- The set of Euclidean distances between a point of the plane and a point of the ellipsoid. -/
noncomputable def distSet (A B C a b c : ℝ) : Set ℝ :=
  {d | ∃ p ∈ plane A B C, ∃ q ∈ ellipsoid a b c,
    d = Real.sqrt ((p.1 - q.1) ^ 2 + (p.2.1 - q.2.1) ^ 2 + (p.2.2 - q.2.2) ^ 2)}

theorem statement (A B C a b c : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (hABC : ¬ (A = 0 ∧ B = 0 ∧ C = 0)) :
    -- the stated condition is exactly "the plane lies outside (does not meet) the ellipsoid"
    ((answer A B C a b c).2 ↔ plane A B C ∩ ellipsoid a b c = ∅) ∧
    -- the shortest distance is the proposed formula unconditionally (0 when the plane meets the ellipsoid)
    IsLeast (distSet A B C a b c) (answer A B C a b c).1 := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ A B C a b c : ℝ, a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0 ∧ ¬ (A = 0 ∧ B = 0 ∧ C = 0) := by
  refine ⟨1, 0, 0, 1, 1, 1, by norm_num, by norm_num, by norm_num, ?_⟩
  norm_num

end PA
