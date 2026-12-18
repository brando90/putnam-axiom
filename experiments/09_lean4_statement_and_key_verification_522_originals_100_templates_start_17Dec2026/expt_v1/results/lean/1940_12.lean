import Mathlib

namespace PA

-- @@core
/-- The surface `a x^2 + b y^2 + c z^2 = 1`. -/
def onQ (a b c : ℝ) (q : ℝ × ℝ × ℝ) : Prop :=
  a * q.1 ^ 2 + b * q.2.1 ^ 2 + c * q.2.2 ^ 2 = 1

def dot (u v : ℝ × ℝ × ℝ) : ℝ := u.1 * v.1 + u.2.1 * v.2.1 + u.2.2 * v.2.2

/-- The plane `{x | dot n x = d}` (with `n ≠ 0`) is tangent to the surface (in ordinary
Euclidean space): it is the tangent plane at some point `q` of the surface, so its normal is
parallel to the gradient `(a q₁, b q₂, c q₃)` at `q` and the plane passes through `q`. -/
def TangentPlane (a b c : ℝ) (n : ℝ × ℝ × ℝ) (d : ℝ) : Prop :=
  n ≠ 0 ∧
    ∃ q : ℝ × ℝ × ℝ, onQ a b c q ∧ dot n q = d ∧
      ∃ t : ℝ, n = t • (a * q.1, b * q.2.1, c * q.2.2)

/-- Points where three mutually perpendicular tangent planes meet. -/
def locus (a b c : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {p | ∃ n₁ n₂ n₃ : ℝ × ℝ × ℝ,
    TangentPlane a b c n₁ (dot n₁ p) ∧ TangentPlane a b c n₂ (dot n₂ p) ∧
    TangentPlane a b c n₃ (dot n₃ p) ∧
    dot n₁ n₂ = 0 ∧ dot n₁ n₃ = 0 ∧ dot n₂ n₃ = 0}

/-- Stored key: the locus is `x^2 + y^2 + z^2 = 1/a + 1/b + 1/c`. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ := fun a b c => 1 / a + 1 / b + 1 / c

theorem statement (a b c : ℝ) (habc : a * b * c ≠ 0) :
    locus a b c = {p | p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 = answer a b c} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c : ℝ, a * b * c ≠ 0 := ⟨1, 1, 1, by norm_num⟩

end PA
