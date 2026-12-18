import Mathlib

namespace PA

-- @@core
/-- The stored reference key: the smallest possible integer distance `AB`. -/
noncomputable abbrev answer : ℕ := 3

/-- `A = (a₁,a₂)`, `B = (b₁,b₂)`, `C = (c₁,c₂)` are lattice points, noncollinear, with
`AB = d`, `AC = m`, `BC = n` all integers (distances are nonnegative, so naturals). -/
theorem statement :
    IsLeast {d : ℕ | ∃ a₁ a₂ b₁ b₂ c₁ c₂ : ℤ, ∃ m n : ℕ,
      (b₁ - a₁) * (c₂ - a₂) - (b₂ - a₂) * (c₁ - a₁) ≠ 0 ∧
      Real.sqrt (((b₁ - a₁ : ℤ) : ℝ) ^ 2 + ((b₂ - a₂ : ℤ) : ℝ) ^ 2) = d ∧
      Real.sqrt (((c₁ - a₁ : ℤ) : ℝ) ^ 2 + ((c₂ - a₂ : ℤ) : ℝ) ^ 2) = m ∧
      Real.sqrt (((c₁ - b₁ : ℤ) : ℝ) ^ 2 + ((c₂ - b₂ : ℤ) : ℝ) ^ 2) = n} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ d : ℕ, ∃ a₁ a₂ b₁ b₂ c₁ c₂ : ℤ, ∃ m n : ℕ,
      (b₁ - a₁) * (c₂ - a₂) - (b₂ - a₂) * (c₁ - a₁) ≠ 0 ∧
      Real.sqrt (((b₁ - a₁ : ℤ) : ℝ) ^ 2 + ((b₂ - a₂ : ℤ) : ℝ) ^ 2) = d ∧
      Real.sqrt (((c₁ - a₁ : ℤ) : ℝ) ^ 2 + ((c₂ - a₂ : ℤ) : ℝ) ^ 2) = m ∧
      Real.sqrt (((c₁ - b₁ : ℤ) : ℝ) ^ 2 + ((c₂ - b₂ : ℤ) : ℝ) ^ 2) = n := by
  refine ⟨3, 0, 0, 3, 0, 0, 4, 4, 5, by norm_num, ?_, ?_, ?_⟩
  · rw [show (((3 - 0 : ℤ) : ℝ) ^ 2 + ((0 - 0 : ℤ) : ℝ) ^ 2) = (3 : ℝ) ^ 2 by norm_num]
    rw [Real.sqrt_sq (by norm_num)]; norm_num
  · rw [show (((0 - 0 : ℤ) : ℝ) ^ 2 + ((4 - 0 : ℤ) : ℝ) ^ 2) = (4 : ℝ) ^ 2 by norm_num]
    rw [Real.sqrt_sq (by norm_num)]; norm_num
  · rw [show (((0 - 3 : ℤ) : ℝ) ^ 2 + ((4 - 0 : ℤ) : ℝ) ^ 2) = (5 : ℝ) ^ 2 by norm_num]
    rw [Real.sqrt_sq (by norm_num)]; norm_num

end PA
