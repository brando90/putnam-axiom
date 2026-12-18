import Mathlib

open EuclideanGeometry

namespace PA

-- @@core

-- The angle `A` in degrees.
noncomputable abbrev answer : ℝ := 12

-- Triangle `ABC` in the Euclidean plane with `∠A < ∠C < 90° < ∠B`.
-- `X` is where the outer (exterior-angle) bisector at `A` meets line `BC`:
-- this bisector is the line through `A` perpendicular to the internal
-- bisector direction `(B-A)/|AB| + (C-A)/|AC|`. Similarly `Y` lies on line `AC` and on the
-- outer bisector at `B`. If `AX = AB` and `BY = AB`, then `∠A = 12°`.
theorem statement
    (A B C X Y : EuclideanSpace ℝ (Fin 2))
    (hT : AffineIndependent ℝ ![A, B, C])
    (h1 : ∠ B A C < ∠ A C B) (h2 : ∠ A C B < Real.pi / 2) (h3 : Real.pi / 2 < ∠ A B C)
    (hX : X ∈ line[ℝ, B, C])
    (hXb : inner ℝ (X -ᵥ A) ((dist A B)⁻¹ • (B -ᵥ A) + (dist A C)⁻¹ • (C -ᵥ A)) = 0)
    (hY : Y ∈ line[ℝ, A, C])
    (hYb : inner ℝ (Y -ᵥ B) ((dist B A)⁻¹ • (A -ᵥ B) + (dist B C)⁻¹ • (C -ᵥ B)) = 0)
    (hAX : dist A X = dist A B) (hBY : dist B Y = dist A B) :
    ∠ B A C = answer * Real.pi / 180 := by
  sorry

-- @@nonvac
-- A concrete witness needs the triangle with angles 12°, 132°, 36° and an exact check
-- of the two bisector-length equalities (trigonometric identities in cos 12°, which has
-- no short closed form). This was not attempted.
-- Numerically (python), A=(0,0), B=(1,0), C=(sin132°/sin36°)(cos12°, sin12°) satisfies all
-- hypotheses with residuals < 1e-10.

end PA
