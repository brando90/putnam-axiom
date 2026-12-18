import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℕ := n ^ n

def Feasible (n k : ℕ) : Prop :=
  ∃ M N : Fin k → Matrix (Fin n) (Fin n) ℝ,
    ∀ i j : Fin k,
      (∃ d : Fin n, (M i * N j) d d = 0) ↔ i ≠ j

theorem statement (n : ℕ) (hn : 0 < n) :
    IsGreatest {k : ℕ | Feasible n k} (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, Nat.zero_lt_one⟩

end PA
