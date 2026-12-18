import Mathlib

open Real

namespace PA

-- @@core
/-- Dot product in three-dimensional Cartesian space. -/
def dot3 (u v : ℝ × ℝ × ℝ) : ℝ :=
  u.1 * v.1 + u.2.1 * v.2.1 + u.2.2 * v.2.2

/-- Orthocenter condition for the tangent plane
`a * X + b * Y - Z = a * x + b * y - z`.
The nonzero conditions ensure three distinct axis intercepts. -/
def OrthoCond (x y z a b : ℝ) : Prop :=
  let d := a * x + b * y - z
  let P : ℝ × ℝ × ℝ := (x, y, z)
  let A : ℝ × ℝ × ℝ := (d / a, 0, 0)
  let B : ℝ × ℝ × ℝ := (0, d / b, 0)
  let C : ℝ × ℝ × ℝ := (0, 0, -d)
  a ≠ 0 ∧ b ≠ 0 ∧ d ≠ 0 ∧
    dot3 (P - A) (B - C) = 0 ∧
    dot3 (P - B) (C - A) = 0 ∧
    dot3 (P - C) (A - B) = 0

/-- The stored reference equation. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ → Prop :=
  fun x y z => x ^ 2 + y ^ 2 + z ^ 2 = 3

/-- A connected differentiable graph through `(1,1,1)` satisfying the
axis-intercept orthocenter condition lies on the reference sphere. -/
theorem statement :
    ∀ (U : Set (ℝ × ℝ)) (f : ℝ × ℝ → ℝ),
      IsOpen U →
      IsPreconnected U →
      ((1 : ℝ), (1 : ℝ)) ∈ U →
      DifferentiableOn ℝ f U →
      f (1, 1) = 1 →
      (∀ p ∈ U,
        OrthoCond p.1 p.2 (f p)
          (fderiv ℝ f p (1, 0))
          (fderiv ℝ f p (0, 1))) →
      ∀ p ∈ U, answer p.1 p.2 (f p) := by
  sorry

-- @@nonvac
/-
A concrete witness is U = Metric.ball (1,1) (1/5) and
f(x,y) = Real.sqrt (3 - x^2 - y^2). On this ball both coordinates
are positive and the radicand is positive. Its partial derivatives
are -x/f and -y/f, which satisfy OrthoCond.

A fully checked Lean proof is not supplied: the reported environment
cannot resolve Mathlib, and local execution was unavailable because
the sandbox failed and the escalation request was rejected.
-/

end PA
