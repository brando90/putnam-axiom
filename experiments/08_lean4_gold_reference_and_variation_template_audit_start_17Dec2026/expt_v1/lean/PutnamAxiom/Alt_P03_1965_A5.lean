import Mathlib.Tactic

namespace PutnamAxiom.Alt_P03_1965_A5

/-- Second formalization by backward recurrence: in any valid permutation of {1..b}, the last element must be 1 or b,
    giving count(1) = 1 and count(b+1) = 2 * count(b). -/
def recOrderings : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | m + 2 => 2 * recOrderings (m + 1)

theorem alt_accepts_gold (b : ℕ) (hb : b ≥ 1) : recOrderings b = 2 ^ (b - 1) := by
  rcases Nat.exists_eq_succ_of_ne_zero (by omega : b ≠ 0) with ⟨k, rfl⟩
  induction k with
  | zero => rfl
  | succ m ih =>
    simp only [recOrderings, ih (by omega)]
    simp [pow_succ, mul_comm]

theorem alt_witness : recOrderings 6 = 32 := by decide

theorem alt_rejects_wrong : recOrderings 6 ≠ 2 ^ (4 - 1) := by decide

end PutnamAxiom.Alt_P03_1965_A5
