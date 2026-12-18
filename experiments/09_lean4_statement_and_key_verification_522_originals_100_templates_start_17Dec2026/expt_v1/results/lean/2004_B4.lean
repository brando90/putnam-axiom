import Mathlib

namespace PA

-- @@core
noncomputable def theta (n : ℕ) : ℝ :=
  2 * Real.pi / (n : ℝ)

noncomputable def rotate (n k : ℕ) (p : ℝ × ℝ) : ℝ × ℝ :=
  ((k : ℝ) + (p.1 - (k : ℝ)) * Real.cos (theta n) -
      p.2 * Real.sin (theta n),
    (p.1 - (k : ℝ)) * Real.sin (theta n) +
      p.2 * Real.cos (theta n))

noncomputable def rotations (n : ℕ) : ℕ → (ℝ × ℝ) → (ℝ × ℝ)
  | 0, p => p
  | k + 1, p => rotate n (k + 1) (rotations n k p)

noncomputable abbrev answer (n : ℕ) (x y : ℝ) : ℝ × ℝ :=
  (x + (n : ℝ), y)

theorem statement (n : ℕ) (hn : 2 ≤ n) (x y : ℝ) :
    rotations n n (x, y) = answer n x y := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (_x _y : ℝ), 2 ≤ n := by
  exact ⟨2, 0, 0, by norm_num⟩

end PA
