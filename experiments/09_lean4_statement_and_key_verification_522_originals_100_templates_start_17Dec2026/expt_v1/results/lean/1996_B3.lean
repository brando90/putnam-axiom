import Mathlib

open Finset

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℚ :=
  (2 * (n : ℚ)^3 + 3 * (n : ℚ)^2 - 11 * (n : ℚ) + 18) / 6

def nextIndex {n : ℕ} (i : Fin n) : Fin n :=
  ⟨(i.val + 1) % n, Nat.mod_lt _ (Nat.zero_lt_of_lt i.isLt)⟩

def cyclicSum {n : ℕ} (p : Equiv.Perm (Fin n)) : ℚ :=
  ∑ i : Fin n, ((p i).val + 1 : ℚ) * ((p (nextIndex i)).val + 1 : ℚ)

theorem statement (n : ℕ) (hn : 2 ≤ n) :
    IsGreatest (Set.range (cyclicSum (n := n))) (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ n : ℕ, 2 ≤ n ∧ (Set.range (cyclicSum (n := n))).Nonempty := by
  refine ⟨2, by decide, ?_⟩
  exact ⟨cyclicSum (Equiv.refl (Fin 2)), Equiv.refl (Fin 2), rfl⟩

end PA
