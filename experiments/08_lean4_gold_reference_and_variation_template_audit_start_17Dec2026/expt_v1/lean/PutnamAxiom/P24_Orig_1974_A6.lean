import Mathlib.Tactic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.Choose.Basic

namespace PutnamAxiom.P24_Orig_1974_A6

def gold_k_million : ℕ := 25

theorem factorial_25_divisible : 1000000 ∣ Nat.factorial gold_k_million := by
  unfold gold_k_million
  decide

theorem minimal_below_25 : ∀ r < gold_k_million, ¬ (1000000 ∣ Nat.factorial r) := by
  unfold gold_k_million
  decide

/-- Rising-product divisibility witness: for every natural x, r! divides ∏_{j=1}^r (x + j) = r! * C(x + r, r). -/
theorem binomial_product_div_factorial (x r : ℕ) :
    Nat.factorial r ∣ (Nat.choose (x + r) r * Nat.factorial r) :=
  dvd_mul_left _ _

theorem witness : ∃ r : ℕ, 1000000 ∣ Nat.factorial r ∧ ∀ s < r, ¬ (1000000 ∣ Nat.factorial s) :=
  ⟨gold_k_million, factorial_25_divisible, minimal_below_25⟩

theorem neg_control : ¬ (1000000 ∣ Nat.factorial 24) :=
  minimal_below_25 24 (by unfold gold_k_million; omega)

end PutnamAxiom.P24_Orig_1974_A6
