import Mathlib

open Set

namespace PA

-- @@core

/-- `X` lies on the line through `P` with direction `d`. -/
def onLine (P d X : ℝ × ℝ × ℝ) : Prop := ∃ t : ℝ, X = P + t • d

/-- The points swept by the variable line: lines that meet
L₁ = {(p,-a,a)} (parallel to the x-axis), L₂ = {(a,q,-a)} (parallel to the y-axis)
and L₃ = {(-a,a,r)} (parallel to the z-axis). -/
def locus (a : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {X | ∃ p q r : ℝ, ∃ d : ℝ × ℝ × ℝ, d ≠ 0 ∧
      onLine (p, -a, a) d (a, q, -a) ∧
      onLine (p, -a, a) d (-a, a, r) ∧
      onLine (p, -a, a) d X}

/-- Reference key: the surface is `x*y + y*z + z*x + a^2 = 0`. -/
noncomputable abbrev answer : ℝ → ℝ × ℝ × ℝ → ℝ :=
  fun a X => X.1 * X.2.1 + X.2.1 * X.2.2 + X.2.2 * X.1 + a ^ 2

/-- The swept locus lies on the surface `answer a = 0`, and that surface is the
closure of the swept locus (so it is the surface the line describes). -/
theorem statement (a : ℝ) (ha : 0 < a) :
    locus a ⊆ {X | answer a X = 0} ∧
    {X | answer a X = 0} ⊆ closure (locus a) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a : ℝ, 0 < a := ⟨1, one_pos⟩

end PA
