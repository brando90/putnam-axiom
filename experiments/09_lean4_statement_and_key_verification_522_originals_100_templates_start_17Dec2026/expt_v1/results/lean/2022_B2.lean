import Mathlib

namespace PA

-- @@core
def admissibleSizes : Set ℕ :=
  {n | 0 < n ∧ ∃ S : Set (Fin 3 → ℝ),
    S.Finite ∧ S.ncard = n ∧
      S = {u | ∃ v ∈ S, ∃ w ∈ S, crossProduct v w = u}}

noncomputable abbrev answer : ℕ := 8

theorem statement :
    admissibleSizes.Finite ∧
      (∑ᶠ n : admissibleSizes, (n : ℕ)) = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, n ∈ admissibleSizes := by
  refine ⟨1, by norm_num, {0}, Set.finite_singleton _, ?_, ?_⟩
  · simp
  · ext u
    simp [eq_comm]

end PA
