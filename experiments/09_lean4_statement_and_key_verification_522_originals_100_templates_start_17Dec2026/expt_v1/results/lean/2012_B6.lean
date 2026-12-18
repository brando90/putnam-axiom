import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 3

/-- Putnam 2012 B6: for an odd prime `p ≡ 2 (mod 3)`, the cubing permutation of `ZMod p`
is even iff `p ≡ answer (mod 4)`. -/
theorem statement (p : ℕ) [hp : Fact p.Prime] (hodd : p ≠ 2) (h3 : p % 3 = 2)
    (π : Equiv.Perm (ZMod p)) (hπ : ∀ x : ZMod p, π x = x ^ 3) :
    Equiv.Perm.sign π = 1 ↔ p % 4 = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (p : ℕ) (_ : Fact p.Prime), p ≠ 2 ∧ p % 3 = 2 ∧
    ∃ π : Equiv.Perm (ZMod p), ∀ x : ZMod p, π x = x ^ 3 := by
  refine ⟨5, ⟨by norm_num⟩, by norm_num, by norm_num, ?_⟩
  refine ⟨⟨fun x => x ^ 3, fun x => x ^ 3, ?_, ?_⟩, fun x => rfl⟩
  · intro x; revert x; decide
  · intro x; revert x; decide

end PA
