import Mathlib

open scoped BigOperators

namespace PA

-- @@core

def d (k : ℕ) : ℕ := (Nat.digits 2 k).count 1

noncomputable abbrev answer (m : ℕ) : ℤ :=
  (-1 : ℤ) ^ m * 2 ^ (m * (m - 1) / 2) * (Nat.factorial m : ℤ)

theorem statement (m : ℕ) (hm : 0 < m) :
    (∑ k ∈ Finset.range (2 ^ m), (-1 : ℤ) ^ d k * (k : ℤ) ^ m) =
      answer m := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ m : ℕ, 0 < m := by
  exact ⟨1, by decide⟩

end PA
