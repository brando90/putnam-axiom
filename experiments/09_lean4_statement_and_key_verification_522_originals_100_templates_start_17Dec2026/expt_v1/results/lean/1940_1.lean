import Mathlib

namespace PA

-- NOTES: The ascending list notation f(1), f(2), ..., f(k) presupposes 1 ≤ k (matching the
-- stored solution's 1 ≤ p ≤ k; note k = 1 is impossible since 1 ∣ f(1), so 1 ≤ k and 2 ≤ k
-- are equivalent). Set.Finite is paired with Set.ncard to rule out the infinite-set junk value 0.

-- @@core
noncomputable abbrev answer : ℕ := 0

theorem statement
    (f : Polynomial ℤ)
    (hf : ∃ k : ℤ, 1 ≤ k ∧ ∀ i : ℤ, 1 ≤ i → i ≤ k → ¬ (k ∣ Polynomial.eval i f)) :
    Set.Finite {r : ℤ | Polynomial.eval r f = 0} ∧
      Set.ncard {r : ℤ | Polynomial.eval r f = 0} = answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ f : Polynomial ℤ,
      ∃ k : ℤ, 1 ≤ k ∧ ∀ i : ℤ, 1 ≤ i → i ≤ k → ¬ (k ∣ Polynomial.eval i f) := by
  refine ⟨Polynomial.C (1 : ℤ), 2, by omega, ?_⟩
  intro i _ _
  rw [Polynomial.eval_C]
  rintro ⟨c, hc⟩
  omega

end PA
