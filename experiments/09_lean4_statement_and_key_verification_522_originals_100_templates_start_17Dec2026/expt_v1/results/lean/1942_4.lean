import Mathlib

open Real Set

namespace PA

-- @@core

/-- Homogenized member `(b, c) ≠ (0, 0)` of the family `b (x + 2y)^2 = c (x + y)`:
`b ≠ 0` gives the conic with `a = c / b`; `b = 0` is the limiting line `x + y = 0`
(`a = ∞`); `c = 0` is the degenerate double line `x + 2y = 0` (`a = 0`). -/
def OnMember (b c x y : ℝ) : Prop :=
  ¬(b = 0 ∧ c = 0) ∧ b * (x + 2 * y) ^ 2 = c * (x + y)

/-- The graph of `f` over `I` is orthogonal to every member of the (homogenized)
family at every common point: the tangent `(1, f' x)` is parallel to the gradient
`(2b(x+2y) - c, 4b(x+2y) - c)`; for the double line `c = 0` (direction `(2,-1)`,
gradient vanishes on it) the tangent is perpendicular to that line. -/
def OrthTraj (f : ℝ → ℝ) (I : Set ℝ) : Prop :=
  ∀ x ∈ I, ∀ b c : ℝ, OnMember b c x (f x) →
    (if c = 0 then 2 * 1 + (-1) * deriv f x = 0
     else (4 * b * (x + 2 * f x) - c) * 1 - (2 * b * (x + 2 * f x) - c) * deriv f x = 0)

/-- Key: trajectories `y + 3x = k x^2` (as `y = k x^2 - 3x`), angle `arctan (1/2)`. -/
noncomputable abbrev answer : (ℝ → ℝ → ℝ) × ℝ :=
  (fun k x => k * x ^ 2 - 3 * x, Real.arctan (1 / 2))

theorem statement :
    -- (1) the orthogonal trajectories (graphs over intervals avoiding x = 0) are exactly the key family
    (∀ p q : ℝ, p < q → (0 ≤ p ∨ q ≤ 0) → ∀ f : ℝ → ℝ, DifferentiableOn ℝ f (Ioo p q) →
      (OrthTraj f (Ioo p q) ↔ ∃ k : ℝ, ∀ x ∈ Ioo p q, f x = answer.1 k x)) ∧
    -- (2) angle at the origin between a member (a ≠ 0, tangent (F_y, -F_x) = (-a, a))
    --     and a trajectory (tangent (1, f'(0)))
    (∀ a : ℝ, a ≠ 0 → ∀ k : ℝ,
      let u1 : ℝ := 4 * (0 + 2 * 0) - a
      let u2 : ℝ := -(2 * (0 + 2 * 0) - a)
      let v1 : ℝ := 1
      let v2 : ℝ := deriv (answer.1 k) 0
      Real.arccos (|u1 * v1 + u2 * v2| /
        (Real.sqrt (u1 ^ 2 + u2 ^ 2) * Real.sqrt (v1 ^ 2 + v2 ^ 2))) = answer.2) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ (p q : ℝ) (f : ℝ → ℝ) (a : ℝ),
    p < q ∧ (0 ≤ p ∨ q ≤ 0) ∧ DifferentiableOn ℝ f (Ioo p q) ∧ a ≠ 0 :=
  ⟨0, 1, fun _ => 0, 1, by norm_num, Or.inl le_rfl, differentiableOn_const 0, one_ne_zero⟩

end PA
