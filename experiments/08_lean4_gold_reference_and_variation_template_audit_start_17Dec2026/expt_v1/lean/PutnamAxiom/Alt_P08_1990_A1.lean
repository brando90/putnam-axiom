import Mathlib.Tactic
import Mathlib.Data.Nat.Factorial.Basic

namespace PutnamAxiom.Alt_P08_1990_A1

/-- Second formalization via operator factorization: let U_n = T_n - 2*T_{n-1}; then U_n - n*U_{n-1} = 2*(U_{n-1} - (n-1)*U_{n-2}). -/
def SatisfiesRecurrence (f : ℕ → ℤ) : Prop :=
  f 0 = 2 ∧ f 1 = 3 ∧ f 2 = 6 ∧
  ∀ n ≥ 3, f n = ((n : ℤ) + 4) * f (n - 1) - 4 * (n : ℤ) * f (n - 2) + (4 * (n : ℤ) - 8) * f (n - 3)

theorem alt_accepts_gold : SatisfiesRecurrence (fun n => (Nat.factorial n : ℤ) + 2 ^ n) := by
  refine ⟨by decide, by decide, by decide, ?_⟩
  intro n hn
  rcases Nat.exists_eq_add_of_le hn with ⟨m, rfl⟩
  have h1 : 3 + m - 1 = m + 2 := by omega
  have h2 : 3 + m - 2 = m + 1 := by omega
  have h3 : 3 + m - 3 = m := by omega
  have h0 : 3 + m = m + 3 := by omega
  rw [h1, h2, h3, h0]
  simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one, pow_succ]
  ring

theorem alt_witness : ((Nat.factorial 6 : ℤ) + 2 ^ 6) = 784 := by decide

theorem alt_rejects_wrong : ¬ SatisfiesRecurrence (fun n => (Nat.factorial n : ℤ) + 2 * (n : ℤ) + 1) := by
  intro h
  have h2 := h.2.2.1
  norm_num at h2

end PutnamAxiom.Alt_P08_1990_A1
