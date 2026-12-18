import Mathlib

open scoped BigOperators

namespace PA

-- @@core
abbrev Position (n : ℤ) := {k : ℤ // k ∈ Finset.Icc 1 n}

def IsLocalMaximum {n : ℤ} (π : Equiv.Perm (Position n))
    (k : Position n) : Prop :=
  ∀ j : Position n,
    (j.val + 1 = k.val ∨ k.val + 1 = j.val) →
      (π j).val < (π k).val

noncomputable def localMaximaCount {n : ℤ}
    (π : Equiv.Perm (Position n)) : ℕ := by
  classical
  exact (Finset.univ.filter (IsLocalMaximum π)).card

noncomputable def averageLocalMaxima (n : ℤ) : ℚ :=
  (∑ π : Equiv.Perm (Position n), (localMaximaCount π : ℚ)) /
    (Fintype.card (Equiv.Perm (Position n)) : ℚ)

noncomputable abbrev answer (n : ℤ) : ℚ := ((n : ℚ) + 1) / 3

theorem statement (n : ℤ) (hn : 1 < n) :
    averageLocalMaxima n = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℤ, 1 < n := by
  exact ⟨2, by norm_num⟩

end PA
