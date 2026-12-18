import Mathlib

namespace PA

-- @@core
abbrev Point := ℝ × ℝ × ℝ

def dot3 (u v : Point) : ℝ :=
  u.1 * v.1 + u.2.1 * v.2.1 + u.2.2 * v.2.2

/-- The plane through `p` with normal `n` has three distinct axis
intercepts, and `p` lies on all three altitudes of their triangle. -/
def OrthocenterPlane (p n : Point) : Prop :=
  let d := dot3 n p
  let A : Point := (d / n.1, 0, 0)
  let B : Point := (0, d / n.2.1, 0)
  let C : Point := (0, 0, d / n.2.2)
  n.1 ≠ 0 ∧ n.2.1 ≠ 0 ∧ n.2.2 ≠ 0 ∧ d ≠ 0 ∧
    dot3 (p - A) (B - C) = 0 ∧
    dot3 (p - B) (C - A) = 0 ∧
    dot3 (p - C) (A - B) = 0

/-- A connected regular C¹ surface through the specified point,
represented locally by regular level sets. -/
def Admissible (S : Set Point) : Prop :=
  IsConnected S ∧ (1, 1, 1) ∈ S ∧
    ∀ p ∈ S, ∃ (V : Set Point) (F : Point → ℝ)
        (L : Point →L[ℝ] ℝ) (n : Point),
      IsOpen V ∧ p ∈ V ∧ ContDiffOn ℝ 1 F V ∧
      (∀ q ∈ V, q ∈ S ↔ F q = 0) ∧
      HasFDerivAt F L p ∧ (∀ v, L v = dot3 n v) ∧
      OrthocenterPlane p n

/-- The stored equation, unchanged. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ → Prop :=
  fun x y z => x ^ 2 + y ^ 2 + z ^ 2 = 3

/-- Under the solution's connected-surface convention, the greatest
admissible surface is the positive-octant portion of the reference equation. -/
theorem statement :
    IsGreatest {S : Set Point | Admissible S}
      {p : Point | 0 < p.1 ∧ 0 < p.2.1 ∧ 0 < p.2.2 ∧
        answer p.1 p.2.1 p.2.2} := by
  sorry

-- @@nonvac
/-- The statement has no hypotheses; existence is part of its conclusion. -/
example : True := trivial

theorem reference_point :
    (1, 1, 1) ∈ {p : Point | 0 < p.1 ∧ 0 < p.2.1 ∧ 0 < p.2.2 ∧
      answer p.1 p.2.1 p.2.2} := by
  norm_num [answer]

end PA
