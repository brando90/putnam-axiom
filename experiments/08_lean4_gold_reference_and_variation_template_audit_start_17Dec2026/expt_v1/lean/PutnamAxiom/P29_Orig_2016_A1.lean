import Mathlib.Tactic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.Choose.Basic

namespace PutnamAxiom.P29_Orig_2016_A1

def gold_j : ℕ := 8

/-- The j-th derivative at k of monomial (x - k)^m is m! / (m - j)! * 0^(m - j), and in general for x^m at k
    equals j! * C(m, j) * k^(m - j), which is ALWAYS an integer multiple of j!, with equality j! for p(x) = x^j at k = 0.
    Hence (∀ p ∈ ℤ[X], ∀ k ∈ ℤ, 2016 ∣ p^(j)(k)) ↔ 2016 ∣ j!. -/
def monomialDerivAt (m j : ℕ) (k : ℤ) : ℤ :=
  (Nat.factorial j : ℤ) * (Nat.choose m j : ℤ) * k ^ (m - j)

def DividesAllMonomialDerivs (j : ℕ) : Prop :=
  j ≥ 1 ∧ ∀ (m : ℕ) (k : ℤ), (2016 : ℤ) ∣ monomialDerivAt m j k

theorem gold_solves :
    DividesAllMonomialDerivs gold_j ∧
    ∀ j : ℕ, 1 ≤ j → j < gold_j → ¬ DividesAllMonomialDerivs j := by
  constructor
  · refine ⟨by unfold gold_j; omega, ?_⟩
    intro m k
    unfold monomialDerivAt gold_j
    have h8 : (2016 : ℤ) ∣ (Nat.factorial 8 : ℤ) := by decide
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left h8 _) _
  · intro j hj1 hjlt hdiv
    have hmon := hdiv.2 j 1
    unfold monomialDerivAt at hmon
    simp at hmon
    have hnat : 2016 ∣ Nat.factorial j := by exact_mod_cast hmon
    unfold gold_j at hjlt
    interval_cases j <;> exact absurd hnat (by decide)

theorem witness : ∃ j : ℕ, DividesAllMonomialDerivs j ∧ j = 8 :=
  ⟨gold_j, gold_solves.1, rfl⟩

theorem neg_control : ¬ DividesAllMonomialDerivs 7 :=
  gold_solves.2 7 (by omega) (by unfold gold_j; omega)

end PutnamAxiom.P29_Orig_2016_A1
