import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1

def admissible (n : ℕ) (x : ℕ → ℝ) : Prop :=
  0 < n ∧ x 0 = 0 ∧ x n = 1 ∧ ∀ i < n, x i < x (i + 1)

def achievable (c : ℝ) : Prop :=
  ∃ (n : ℕ) (x : ℕ → ℝ), admissible n x ∧
    (∑ i ∈ Finset.range n,
      (x (i + 1) ^ 3 - x i * x (i + 1) ^ 2)) = c

theorem statement : IsGreatest {c : ℝ | achievable c} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (x : ℕ → ℝ), admissible n x := by
  refine ⟨1, fun i => (i : ℝ), ?_⟩
  norm_num [admissible]

example : True := trivial

end PA
