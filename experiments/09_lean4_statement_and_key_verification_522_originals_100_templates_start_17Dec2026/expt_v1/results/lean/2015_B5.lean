import Mathlib

namespace PA

-- @@core
/-- Number of permutations of `{1,…,n}` (encoded as `Fin n`, values shifted by 1)
such that adjacent positions map to values differing by at most 2. -/
noncomputable def P (n : ℕ) : ℕ :=
  (Finset.univ.filter (fun π : Equiv.Perm (Fin n) =>
    ∀ i j : Fin n, |((i : ℕ) : ℤ) - ((j : ℕ) : ℤ)| = 1 →
      |((π i : ℕ) : ℤ) - ((π j : ℕ) : ℤ)| ≤ 2)).card

noncomputable abbrev answer : ℤ := 4

theorem statement : ∀ n : ℕ, 2 ≤ n →
    ((P (n + 5) : ℤ) - P (n + 4) - P (n + 3) + P n) = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 ≤ n := ⟨2, le_refl 2⟩

end PA
