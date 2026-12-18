import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ → ℕ := fun n => 2 * n - 3

noncomputable def averages (S : Finset ℝ) : Finset ℝ := by
  classical
  exact ((S.product S).filter (fun p => p.1 ≠ p.2)).image
    (fun p => (p.1 + p.2) / 2)

theorem statement (n : ℕ) (hn : 2 ≤ n) :
    IsLeast {m : ℕ | ∃ S : Finset ℝ,
      S.card = n ∧ (averages S).card = m} (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 ≤ n := by
  exact ⟨2, le_rfl⟩

end PA
