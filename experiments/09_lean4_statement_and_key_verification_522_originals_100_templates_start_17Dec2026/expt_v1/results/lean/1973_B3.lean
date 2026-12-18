import Mathlib

namespace PA

-- @@core
def admissible (p : ℤ) : Prop :=
  1 < p ∧ ∀ x : ℤ, 0 ≤ x → x < p →
    Nat.Prime (x ^ 2 - x + p).toNat

noncomputable abbrev answer (p : ℤ) : ℤ × ℤ × ℤ := (1, -1, p)

theorem statement (p : ℤ) (hp : admissible p) :
    ∀ a b c : ℤ,
      (b ^ 2 - 4 * a * c = 1 - 4 * p ∧
        0 < a ∧ a ≤ c ∧ -a ≤ b ∧ b < a) ↔
      (a, b, c) = answer p := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℤ, admissible p := by
  refine ⟨2, ?_⟩
  constructor
  · norm_num
  · intro x hx0 hxp
    interval_cases x <;> norm_num <;> decide

end PA
