import Mathlib.Tactic
import Mathlib.Data.Nat.Factorial.Basic

namespace PutnamAxiom.P26_Orig_1990_A1

def T_seq : ℕ → ℤ
  | 0 => 2
  | 1 => 3
  | 2 => 6
  | n + 3 => ((n : ℤ) + 7) * T_seq (n + 2) - 4 * ((n : ℤ) + 3) * T_seq (n + 1) +
             (4 * ((n : ℤ) + 3) - 8) * T_seq n

def gold_formula (n : ℕ) : ℤ := (Nat.factorial n : ℤ) + 2 ^ n

theorem witness : T_seq 3 = 14 ∧ T_seq 4 = 40 ∧ T_seq 5 = 152 := by
  decide

theorem gold_solves : ∀ n : ℕ, T_seq n = gold_formula n
  | 0 => by decide
  | 1 => by decide
  | 2 => by decide
  | n + 3 => by
    have ih0 := gold_solves n
    have ih1 := gold_solves (n + 1)
    have ih2 := gold_solves (n + 2)
    simp only [T_seq, ih0, ih1, ih2, gold_formula]
    simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one, pow_succ]
    ring

theorem neg_control : T_seq 4 ≠ (Nat.factorial 4 : ℤ) + 3 ^ 4 := by
  decide

end PutnamAxiom.P26_Orig_1990_A1
