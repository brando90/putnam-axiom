import Mathlib.Tactic
import Mathlib.Data.Nat.Factorial.Basic

namespace P26

def T_seq : ℕ → ℤ
  | 0 => 2
  | 1 => 3
  | 2 => 6
  | n + 3 => ((n : ℤ) + 7) * T_seq (n + 2) - 4 * ((n : ℤ) + 3) * T_seq (n + 1) +
             (4 * ((n : ℤ) + 3) - 8) * T_seq n

def gold (n : ℕ) : ℤ := (Nat.factorial n : ℤ) + 2 ^ n

theorem witness : T_seq 3 = 14 ∧ T_seq 4 = 40 ∧ T_seq 5 = 152 := by
  decide

theorem gold_solves : ∀ n : ℕ, T_seq n = gold n
  | 0 => by decide
  | 1 => by decide
  | 2 => by decide
  | n + 3 => by
    have ih0 := gold_solves n
    have ih1 := gold_solves (n + 1)
    have ih2 := gold_solves (n + 2)
    simp only [T_seq, ih0, ih1, ih2, gold]
    simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one, pow_succ]
    ring

-- Recurrence and induction from expt_v1 P26. Apply both answers to the same specification.
def Spec (a : ℕ → ℤ) : Prop := ∀ n, T_seq n = a n
def wrong (n : ℕ) : ℤ := (Nat.factorial n : ℤ) + 3 ^ n

theorem solves : Spec gold := gold_solves
theorem unique (a : ℕ → ℤ) (h : Spec a) : a = gold :=
  funext fun n => (h n).symm.trans (solves n)

theorem negative : ¬ Spec wrong := fun h => (by decide : T_seq 4 ≠ wrong 4) (h 4)

end P26
