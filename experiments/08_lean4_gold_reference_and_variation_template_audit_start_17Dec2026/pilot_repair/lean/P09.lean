-- Adapted from expt_v1/lean/PutnamAxiom/P09_Var_1955_1.lean
import Mathlib.Tactic
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.Factorization.Basic

namespace P09

def template_ans : ℕ := 0

def DistinctPrimes (a b : ℕ) : Prop := Nat.Prime a ∧ Nat.Prime b ∧ a ≠ b

def IsLinearZero (a b : ℕ) (m n p : ℤ) : Prop :=
  (m : ℝ) + (n : ℝ) * Real.sqrt a + (p : ℝ) * Real.sqrt b = 0

theorem witness : ∃ a b : ℕ, DistinctPrimes a b ∧ IsLinearZero a b 0 0 0 := by
  refine ⟨2, 3, ⟨by decide, by decide, by decide⟩, ?_⟩
  unfold IsLinearZero
  simp

lemma no_nat_sq_eq_odd_factor (N q x y : ℕ) (hN : N ≠ 0) (hx : x ≠ 0)
    (hodd : N.factorization q = 1) (heq : N * x ^ 2 = y ^ 2) : False := by
  have hy : y ≠ 0 := by
    intro hy0
    rw [hy0, zero_pow (by norm_num)] at heq
    have hmul : N * x ^ 2 ≠ 0 := mul_ne_zero hN (pow_ne_zero 2 hx)
    exact hmul heq
  have hf : (N * x ^ 2).factorization q = (y ^ 2).factorization q :=
    congrArg (fun k => k.factorization q) heq
  rw [Nat.factorization_mul hN (pow_ne_zero 2 hx), Nat.factorization_pow, Nat.factorization_pow] at hf
  simp only [Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul, hodd] at hf
  omega

lemma no_int_sq_prime (a : ℕ) (ha : Nat.Prime a) (x y : ℤ) (hx : x ≠ 0)
    (heq : (a : ℝ) * (x : ℝ) ^ 2 = (y : ℝ) ^ 2) : False := by
  have hnat : a * x.natAbs ^ 2 = y.natAbs ^ 2 := by
    have hint : (a : ℤ) * x ^ 2 = y ^ 2 := by exact_mod_cast heq
    have hcast : ((a * x.natAbs ^ 2 : ℕ) : ℤ) = ((y.natAbs ^ 2 : ℕ) : ℤ) := by
      simp only [Nat.cast_mul, Nat.cast_pow, Int.natCast_natAbs, sq_abs]
      exact hint
    exact Int.ofNat.inj hcast
  exact no_nat_sq_eq_odd_factor a a x.natAbs y.natAbs ha.ne_zero (Int.natAbs_ne_zero.mpr hx)
    (Nat.Prime.factorization_self ha) hnat

lemma no_int_sq_mul_primes (a b : ℕ) (ha : Nat.Prime a) (hb : Nat.Prime b) (hab : a ≠ b)
    (x y : ℤ) (hx : x ≠ 0) (heq : (a : ℝ) * (b : ℝ) * (x : ℝ) ^ 2 = (y : ℝ) ^ 2) : False := by
  have hnat : (a * b) * x.natAbs ^ 2 = y.natAbs ^ 2 := by
    have hint : (a : ℤ) * (b : ℤ) * x ^ 2 = y ^ 2 := by exact_mod_cast heq
    have hcast : (((a * b) * x.natAbs ^ 2 : ℕ) : ℤ) = ((y.natAbs ^ 2 : ℕ) : ℤ) := by
      simp only [Nat.cast_mul, Nat.cast_pow, Int.natCast_natAbs, sq_abs]
      linarith
    exact Int.ofNat.inj hcast
  have hfact : (a * b).factorization a = 1 := by
    rw [Nat.factorization_mul ha.ne_zero hb.ne_zero, Finsupp.add_apply,
        Nat.Prime.factorization_self ha, Nat.factorization_eq_zero_of_not_dvd]
    intro hdvd
    rcases hb.eq_one_or_self_of_dvd a hdvd with h1 | h2
    · exact ha.ne_one h1
    · exact hab h2
  exact no_nat_sq_eq_odd_factor (a * b) a x.natAbs y.natAbs (mul_ne_zero ha.ne_zero hb.ne_zero)
    (Int.natAbs_ne_zero.mpr hx) hfact hnat

theorem gold_solves (a b : ℕ) (hd : DistinctPrimes a b) (m n p : ℤ)
    (hz : IsLinearZero a b m n p) : m = 0 ∧ n = 0 ∧ p = 0 := by
  rcases hd with ⟨ha, hb, hab⟩
  unfold IsLinearZero at hz
  by_cases hn : n = 0
  · by_cases hp : p = 0
    · subst hn; subst hp
      simp at hz
      exact ⟨hz, rfl, rfl⟩
    · subst hn
      simp at hz
      have hsq : (b : ℝ) * (p : ℝ) ^ 2 = ((-m : ℤ) : ℝ) ^ 2 := by
        have h1 : (p : ℝ) * Real.sqrt b = -(m : ℝ) := by linarith
        have h2 : ((p : ℝ) * Real.sqrt b) ^ 2 = (-(m : ℝ)) ^ 2 := congrArg (fun u => u ^ 2) h1
        have hsb : Real.sqrt b ^ 2 = (b : ℝ) := Real.sq_sqrt (by positivity)
        push_cast
        nlinarith
      exact False.elim (no_int_sq_prime b hb p (-m) hp hsq)
  · by_cases hp : p = 0
    · subst hp
      simp at hz
      have hsq : (a : ℝ) * (n : ℝ) ^ 2 = ((-m : ℤ) : ℝ) ^ 2 := by
        have h1 : (n : ℝ) * Real.sqrt a = -(m : ℝ) := by linarith
        have h2 : ((n : ℝ) * Real.sqrt a) ^ 2 = (-(m : ℝ)) ^ 2 := congrArg (fun u => u ^ 2) h1
        have hsa : Real.sqrt a ^ 2 = (a : ℝ) := Real.sq_sqrt (by positivity)
        push_cast
        nlinarith
      exact False.elim (no_int_sq_prime a ha n (-m) hn hsq)
    · have h1 : (n : ℝ) * Real.sqrt a + (p : ℝ) * Real.sqrt b = -(m : ℝ) := by linarith
      have h2 : ((n : ℝ) * Real.sqrt a + (p : ℝ) * Real.sqrt b) ^ 2 = (-(m : ℝ)) ^ 2 :=
        congrArg (fun u => u ^ 2) h1
      have hsa : Real.sqrt a ^ 2 = (a : ℝ) := Real.sq_sqrt (by positivity)
      have hsb : Real.sqrt b ^ 2 = (b : ℝ) := Real.sq_sqrt (by positivity)
      have h3 : 2 * (n : ℝ) * (p : ℝ) * (Real.sqrt a * Real.sqrt b) =
          (m : ℝ) ^ 2 - (a : ℝ) * (n : ℝ) ^ 2 - (b : ℝ) * (p : ℝ) ^ 2 := by nlinarith
      have h4 : (2 * (n : ℝ) * (p : ℝ) * (Real.sqrt a * Real.sqrt b)) ^ 2 =
          ((m : ℝ) ^ 2 - (a : ℝ) * (n : ℝ) ^ 2 - (b : ℝ) * (p : ℝ) ^ 2) ^ 2 :=
        congrArg (fun u => u ^ 2) h3
      have hsab : (Real.sqrt a * Real.sqrt b) ^ 2 = (a : ℝ) * (b : ℝ) := by
        rw [mul_pow, hsa, hsb]
      have hsq : (a : ℝ) * (b : ℝ) * ((2 * n * p : ℤ) : ℝ) ^ 2 =
          ((m ^ 2 - (a : ℤ) * n ^ 2 - (b : ℤ) * p ^ 2 : ℤ) : ℝ) ^ 2 := by
        push_cast
        nlinarith [h4, hsab]
      have h2np : (2 * n * p : ℤ) ≠ 0 := mul_ne_zero (mul_ne_zero (by norm_num) hn) hp
      exact False.elim (no_int_sq_mul_primes a b ha hb hab (2 * n * p)
        (m ^ 2 - (a : ℤ) * n ^ 2 - (b : ℤ) * p ^ 2) h2np hsq)

def solutions (a b : ℕ) := {v : ℤ × ℤ × ℤ |
  IsLinearZero a b v.1 v.2.1 v.2.2 ∧ v ≠ (0,0,0)}
def Spec (a b k : ℕ) := (solutions a b).Finite ∧ (solutions a b).ncard = k
theorem empty (a b : ℕ) (h : DistinctPrimes a b) : solutions a b = ∅ := by
  apply Set.eq_empty_iff_forall_notMem.mpr
  rintro ⟨m,n,p⟩ ⟨hz,hne⟩
  obtain ⟨rfl,rfl,rfl⟩ := gold_solves a b h m n p hz
  exact hne rfl
theorem solves (a b : ℕ) (h : DistinctPrimes a b) : Spec a b template_ans := by
  simp [Spec,empty a b h,template_ans]
theorem negative (a b : ℕ) (h : DistinctPrimes a b) : ¬ Spec a b 1 := by
  simp [Spec,empty a b h]
theorem frozen : DistinctPrimes 3 13 ∧ DistinctPrimes 23 29 ∧ DistinctPrimes 53 23 ∧
    DistinctPrimes 2 73 ∧ DistinctPrimes 29 71 := by unfold DistinctPrimes; decide
end P09
