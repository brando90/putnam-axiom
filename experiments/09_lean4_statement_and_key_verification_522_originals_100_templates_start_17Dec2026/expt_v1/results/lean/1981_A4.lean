import Mathlib

namespace PA

-- @@core
def Interior (p : ℝ × ℝ) : Prop :=
  0 < p.1 ∧ p.1 < 1 ∧ 0 < p.2 ∧ p.2 < 1

-- Unfolding reflections gives straight motion p + t * v.
-- Corner images are precisely the integer lattice points.
-- A corner encounter by T exists exactly when first escape occurs by T.
def escapeDirections (p : ℝ × ℝ) (T : ℝ) : Set (ℝ × ℝ) :=
  {v | v.1 ^ 2 + v.2 ^ 2 = 1 ∧
    ∃ t : ℝ, 0 < t ∧ t ≤ T ∧
      ∃ m n : ℤ, p.1 + t * v.1 = (m : ℝ) ∧
        p.2 + t * v.2 = (n : ℝ)}

noncomputable def N (p : ℝ × ℝ) (T : ℝ) : ℕ :=
  (escapeDirections p T).ncard

noncomputable abbrev answer : ℝ := Real.pi

theorem statement :
    IsLeast {a : ℝ | ∃ b c : ℝ,
      ∀ p : ℝ × ℝ, Interior p → ∀ T : ℝ, 0 < T →
        (escapeDirections p T).Finite ∧
        (N p T : ℝ) ≤ a * T ^ 2 + b * T + c} answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (p : ℝ × ℝ) (T : ℝ), Interior p ∧ 0 < T := by
  refine ⟨(1 / 2, 1 / 2), 1, ?_⟩
  norm_num [Interior]

example : True := trivial

end PA
