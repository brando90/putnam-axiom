import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 1

def admissible (n : ℕ) (s : Finset ℕ) : Prop :=
  s.card = n + 1 ∧ ∀ a ∈ s, 0 < a ∧ a ≤ 2 * n

noncomputable def divisorCount (s : Finset ℕ) : ℕ := by
  classical
  exact (s.filter (fun a => ∃ b ∈ s, a ≠ b ∧ a ∣ b)).card

theorem statement (n : ℕ) (hn : 0 < n) :
    IsLeast {k : ℕ | ∃ s : Finset ℕ,
      admissible n s ∧ divisorCount s = k} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (s : Finset ℕ),
    0 < n ∧ admissible n s := by
  refine ⟨1, {1, 2}, ?_⟩
  norm_num [admissible]

end PA
