import Mathlib

open EuclideanGeometry Real

namespace PA

-- @@core
/-- All template parameters (A, B, C) are vertex letters only (rename-only). -/
def Dom : Prop := True

/-- The angle at vertex A, in degrees. -/
noncomputable abbrev answer : ℝ := 12

/-- Triangle ABC in the plane with ∠A < ∠C < 90° < ∠B. X is on line BC and on the exterior-angle
bisector at A (∠XAB + ∠XAC = π characterizes the exterior-angle bisector line through A
among points X ≠ A); Y is on line AC and on the exterior-angle bisector at B. If AX = AB and
BY = AB, then ∠A = answer degrees. -/
theorem statement (_h : Dom) :
    ∀ A B C X Y : EuclideanSpace ℝ (Fin 2),
      AffineIndependent ℝ ![A, B, C] →
      ∠ B A C < ∠ A C B → ∠ A C B < π / 2 → π / 2 < ∠ A B C →
      X ∈ line[ℝ, B, C] → ∠ X A B + ∠ X A C = π →
      Y ∈ line[ℝ, A, C] → ∠ Y B A + ∠ Y B C = π →
      dist A X = dist A B → dist B Y = dist A B →
      ∠ B A C = answer * π / 180 := by sorry

-- @@nonvac
-- No fully proved witness: the unique configuration has angles 12°, 132°, 36°, whose
-- coordinates involve cos/sin of π/15; proving the EuclideanGeometry.angle equalities
-- (arccos of such expressions) and the two length equalities in Lean was not attempted.
-- Numerically verified: A=(0,0), B=(1,0), angles 12°,132°,36° gives AX = BY = AB to 1e-15.

end PA
