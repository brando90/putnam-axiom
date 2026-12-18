import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := -1

def Recurrence (c : ℕ → ℝ) : Prop :=
  c 1 = 1 ∧
  (∀ n : ℕ, 0 < n → c (2 * n) = c n) ∧
  (∀ n : ℕ, 0 < n → c (2 * n + 1) = (-1 : ℝ) ^ n * c n)

theorem statement (c : ℕ → ℝ) (hc : Recurrence c) :
    (∑ n ∈ Finset.Icc 1 2013, c n * c (n + 2)) = answer := by
  sorry

-- @@nonvac
noncomputable def witness (n : ℕ) : ℝ :=
  if n ≤ 1 then 1
  else if n % 2 = 0 then witness (n / 2)
  else (-1 : ℝ) ^ (n / 2) * witness (n / 2)
termination_by n
decreasing_by all_goals omega

theorem nonvacuity : ∃ c : ℕ → ℝ, Recurrence c := by
  refine ⟨witness, ?_, ?_, ?_⟩
  · rw [witness]
    norm_num
  · intro n hn
    have h : ¬ 2 * n ≤ 1 := by omega
    rw [witness]
    simp [h]
  · intro n hn
    have h : ¬ 2 * n + 1 ≤ 1 := by omega
    rw [witness]
    simp [h, Nat.add_div]

end PA
