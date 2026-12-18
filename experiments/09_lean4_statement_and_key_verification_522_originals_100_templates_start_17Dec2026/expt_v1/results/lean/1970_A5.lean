import Mathlib

namespace PA

-- @@core

/-- Reference key: the largest radius is `b`. It is written as a function of the semi-axes `(a, b, c)`. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ := fun _ b _ => b

/-- A circle in ℝ³ has a center `(p₁,p₂,p₃)`, a nonzero plane normal `(n₁,n₂,n₃)` and a radius `r > 0`.
It is the set of points at distance `r` from the center that lie in the plane through the center
orthogonal to the normal. The circle "lies on" the ellipsoid when every point of it satisfies the
ellipsoid equation. The statement says `b` is the largest such radius. -/
theorem statement (a b c : ℝ) (hc : 0 < c) (hcb : c < b) (hba : b < a) :
    IsGreatest
      {r : ℝ | 0 < r ∧ ∃ p₁ p₂ p₃ n₁ n₂ n₃ : ℝ, (n₁, n₂, n₃) ≠ ((0 : ℝ), (0 : ℝ), (0 : ℝ)) ∧
        ∀ x y z : ℝ,
          (x - p₁) ^ 2 + (y - p₂) ^ 2 + (z - p₃) ^ 2 = r ^ 2 →
          n₁ * (x - p₁) + n₂ * (y - p₂) + n₃ * (z - p₃) = 0 →
          x ^ 2 / a ^ 2 + y ^ 2 / b ^ 2 + z ^ 2 / c ^ 2 = 1}
      (answer a b c) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a b c : ℝ, 0 < c ∧ c < b ∧ b < a :=
  ⟨3, 2, 1, by norm_num⟩

end PA
