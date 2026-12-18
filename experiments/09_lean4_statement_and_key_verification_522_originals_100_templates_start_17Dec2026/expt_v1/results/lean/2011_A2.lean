import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 3 / 2

-- Index 0 represents the first term of each source sequence.
def Admissible (a b : ℕ → ℝ) : Prop :=
  (∀ n, 0 < a n) ∧
  (∀ n, 0 < b n) ∧
  a 0 = 1 ∧ b 0 = 1 ∧
  (∀ n, b (n + 1) = b n * a (n + 1) - 2) ∧
  (∃ B : ℝ, ∀ n, b n ≤ B)

theorem statement (a b : ℕ → ℝ) (h : Admissible a b) :
    HasSum (fun n : ℕ => 1 / (∏ j ∈ Finset.range (n + 1), a j)) answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℕ → ℝ, Admissible a b := by
  refine ⟨(fun n => if n = 0 then 1 else 3), (fun _ => 1), ?_⟩
  unfold Admissible
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro n
    dsimp only
    split_ifs <;> norm_num
  · intro n
    norm_num
  · norm_num
  · rfl
  · intro n
    norm_num
  · exact ⟨1, fun _ => le_rfl⟩

end PA
