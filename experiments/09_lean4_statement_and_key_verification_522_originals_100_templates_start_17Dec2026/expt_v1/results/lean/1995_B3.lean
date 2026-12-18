import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℤ :=
  if n = 1 then 45 else if n = 2 then 20250 else 0

-- Rows are read left to right, from the top row to the bottom row.
noncomputable def determinantSum (n : ℕ) (hn : 0 < n) : ℤ :=
  ∑ M ∈ (Finset.univ : Finset (Matrix (Fin n) (Fin n) (Fin 10))).filter
      (fun M => M ⟨0, hn⟩ ⟨0, hn⟩ ≠ 0),
    Matrix.det (fun i j => ((M i j).val : ℤ))

theorem statement (n : ℕ) (hn : 0 < n) :
    determinantSum n hn = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, Nat.zero_lt_one⟩

end PA
