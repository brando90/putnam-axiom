import Mathlib

open scoped BigOperators

namespace PA

-- @@core

def Hyp (u : ℕ → ℝ) : Prop :=
  (∀ n : ℕ, HasSum (fun k : ℕ => (u (n + k + 1)) ^ 2) (u n)) ∧
    Summable u

noncomputable abbrev answer : ℝ := 0

theorem statement :
    IsGreatest {x : ℝ | ∃ u : ℕ → ℝ, ∃ k : ℕ, Hyp u ∧ u k = x} answer := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ u : ℕ → ℝ,
      (∀ n : ℕ, HasSum (fun k : ℕ => (u (n + k + 1)) ^ 2) (u n)) ∧
        Summable u := by
  refine ⟨fun _ => 0, ?_, ?_⟩
  · intro n
    simpa using (hasSum_zero : HasSum (fun _ : ℕ => (0 : ℝ)) 0)
  · exact summable_zero

end PA
