import Mathlib

namespace PA

-- @@core
/-- The parabola `y^2 = a (x - h)` (axis the x-axis, vertex `(h, 0)`), given by `c = (a, h)`. -/
def parab (c : ℝ × ℝ) : Set (ℝ × ℝ) := {q | q.2 ^ 2 = c.1 * (q.1 - c.2)}

/-- Locus of the centroid of the triangle formed by the vertex `(h, 0)` and two points
`A, B` of `y^2 = a (x - h)` whose tangents are perpendicular. The tangent direction at
`(x₀, y₀)` is `(2 y₀, a)`, so perpendicularity is `(2 y₁)(2 y₂) + a * a = 0`. -/
def locus (c : ℝ × ℝ) : Set (ℝ × ℝ) :=
  {G | ∃ A B : ℝ × ℝ, A ∈ parab c ∧ B ∈ parab c ∧
      (2 * A.2) * (2 * B.2) + c.1 * c.1 = 0 ∧
      G = ((A.1 + B.1 + c.2) / 3, (A.2 + B.2 + 0) / 3)}

noncomputable abbrev answer (m : ℝ) (n : ℕ) (x : ℝ) : ℝ :=
  (1 / 3 ^ n) * m * (x - m / 4 * (1 - 1 / 3 ^ n))

theorem statement (m : ℝ) (hm : m ≠ 0) :
    (∃ p : ℕ → ℝ × ℝ, p 0 = (m, 0) ∧ ∀ k, locus (p k) = parab (p (k + 1))) ∧
    (∀ p : ℕ → ℝ × ℝ, p 0 = (m, 0) → (∀ k, locus (p k) = parab (p (k + 1))) →
      ∀ n : ℕ, parab (p n) = {q : ℝ × ℝ | q.2 ^ 2 = answer m n q.1}) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ m : ℝ, m ≠ 0 := ⟨1, one_ne_zero⟩

end PA
