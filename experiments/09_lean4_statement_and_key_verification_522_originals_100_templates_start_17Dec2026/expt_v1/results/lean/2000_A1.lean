import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (A : ℝ) : ℝ := A ^ 2

def possibleValues (A : ℝ) : Set ℝ :=
  {s | ∃ x : ℕ → ℝ,
    (∀ j, 0 < x j) ∧ HasSum x A ∧ HasSum (fun j => (x j) ^ 2) s}

theorem statement (A : ℝ) (hA : 0 < A) :
    ∃ lower upper : ℝ,
      IsGLB (possibleValues A) lower ∧
      IsLUB (possibleValues A) upper ∧
      lower + upper = answer A := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ A : ℝ, 0 < A ∧ ∃ x : ℕ → ℝ,
      (∀ j, 0 < x j) ∧ HasSum x A := by
  refine ⟨2, by norm_num, fun j => (1 / 2 : ℝ) ^ j, ?_, ?_⟩
  · intro j
    positivity
  · have h :=
      (hasSum_geometric_of_lt_one
        (show (0 : ℝ) ≤ 1 / 2 by norm_num)
        (show (1 / 2 : ℝ) < 1 by norm_num))
    norm_num at h ⊢
    exact h

end PA
