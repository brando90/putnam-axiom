import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : (ℕ → Prop) × (ℕ → Prop) :=
  (fun p => p % 8 = 1, fun p => p % 8 = 5)

theorem statement (p : ℕ) (hp : Nat.Prime p) (hgt : 2 < p) :
    ((∃ x y : ℤ, (p : ℤ) = x ^ 2 + 16 * y ^ 2) ↔ answer.1 p) ∧
    ((∃ x y : ℤ, (p : ℤ) = 4 * x ^ 2 + 4 * x * y + 5 * y ^ 2) ↔
      answer.2 p) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, Nat.Prime p ∧ 2 < p := by
  refine ⟨5, ?_, ?_⟩ <;> norm_num

end PA
