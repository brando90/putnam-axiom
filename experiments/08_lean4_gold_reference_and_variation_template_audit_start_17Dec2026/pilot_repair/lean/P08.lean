-- Adapted from expt_v1/lean/PutnamAxiom/P08_Var_1952_1.lean
import Mathlib.Tactic

namespace P08

def template_ans : ℕ := 0

def homEval (n : ℕ) (a : ℕ → ℤ) (p q : ℤ) : ℤ :=
  ∑ i ∈ Finset.range (n + 1), a i * p ^ (n - i) * q ^ i

def OddPolyHyp (n : ℕ) (a : ℕ → ℤ) : Prop :=
  n ≥ 1 ∧ a 0 % 2 ≠ 0 ∧ a n % 2 ≠ 0 ∧ (∑ i ∈ Finset.range (n + 1), a i) % 2 ≠ 0

theorem witness : ∃ (n : ℕ) (a : ℕ → ℤ), OddPolyHyp n a := by
  refine ⟨2, fun _ => 1, ?_⟩
  unfold OddPolyHyp
  norm_num

lemma pow_even_mod_two (x : ℤ) (k : ℕ) (hk : k ≥ 1) (hx : x % 2 = 0) : (x ^ k) % 2 = 0 := by
  rcases Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0) with ⟨m, rfl⟩
  rw [pow_succ, Int.mul_emod, hx, mul_zero, Int.zero_emod]

lemma pow_odd_mod_two (x : ℤ) (k : ℕ) (hx : x % 2 ≠ 0) : (x ^ k) % 2 = 1 := by
  have hx1 : x % 2 = 1 := by omega
  induction k with
  | zero => simp
  | succ m ih =>
    rw [pow_succ, Int.mul_emod, ih, hx1]
    norm_num

theorem gold_solves (n : ℕ) (a : ℕ → ℤ) (h : OddPolyHyp n a)
    (p q : ℤ) (hcop : ¬ (p % 2 = 0 ∧ q % 2 = 0)) :
    homEval n a p q ≠ 0 := by
  rcases h with ⟨_, ha0, han, hsum⟩
  intro hzero
  unfold homEval at hzero
  by_cases hp : p % 2 = 0
  · have hq : q % 2 ≠ 0 := fun hqe => hcop ⟨hp, hqe⟩
    have hsplit : (∑ i ∈ Finset.range (n + 1), a i * p ^ (n - i) * q ^ i) =
        (∑ i ∈ Finset.range n, a i * p ^ (n - i) * q ^ i) + a n * q ^ n := by
      rw [Finset.sum_range_succ, Nat.sub_self, pow_zero, mul_one]
    have hpref : (∑ i ∈ Finset.range n, a i * p ^ (n - i) * q ^ i) % 2 = 0 := by
      apply Finset.sum_induction _ (fun z => z % 2 = 0)
      · intro x y hx hy; omega
      · rfl
      · intro i hi
        have hlt : i < n := Finset.mem_range.mp hi
        have hpe : (p ^ (n - i)) % 2 = 0 := pow_even_mod_two p (n - i) (by omega) hp
        rw [Int.mul_emod, Int.mul_emod (a i), hpe]
        norm_num
    have hlast : (a n * q ^ n) % 2 ≠ 0 := by
      have hqo := pow_odd_mod_two q n hq
      rw [Int.mul_emod, hqo]
      omega
    omega
  · by_cases hq : q % 2 = 0
    · have hsplit : (∑ i ∈ Finset.range (n + 1), a i * p ^ (n - i) * q ^ i) =
          a 0 * p ^ n + ∑ i ∈ Finset.range n, a (i + 1) * p ^ (n - (i + 1)) * q ^ (i + 1) := by
        rw [Finset.sum_range_succ']
        simp
        ring
      have hsuf : (∑ i ∈ Finset.range n, a (i + 1) * p ^ (n - (i + 1)) * q ^ (i + 1)) % 2 = 0 := by
        apply Finset.sum_induction _ (fun z => z % 2 = 0)
        · intro x y hx hy; omega
        · rfl
        · intro i _
          have hqe : (q ^ (i + 1)) % 2 = 0 := pow_even_mod_two q (i + 1) (by omega) hq
          rw [Int.mul_emod, hqe]
          norm_num
      have hfirst : (a 0 * p ^ n) % 2 ≠ 0 := by
        have hpo := pow_odd_mod_two p n hp
        rw [Int.mul_emod, hpo]
        omega
      omega
    · have hmod : (∑ i ∈ Finset.range (n + 1), a i * p ^ (n - i) * q ^ i) % 2 =
          (∑ i ∈ Finset.range (n + 1), a i) % 2 := by
        have hterm : ∀ i ∈ Finset.range (n + 1), (a i * p ^ (n - i) * q ^ i) % 2 = a i % 2 := by
          intro i _
          have hpo := pow_odd_mod_two p (n - i) hp
          have hqo := pow_odd_mod_two q i hq
          rw [Int.mul_emod, Int.mul_emod (a i), hpo, hqo]
          omega
        rw [Finset.sum_int_mod, Finset.sum_congr rfl hterm, ← Finset.sum_int_mod]
      omega

def roots (n : ℕ) (a : ℕ → ℤ) :=
  {x : ℚ | (∑ i ∈ Finset.range (n+1), (a i : ℚ)*x^(n-i)) = 0}
def Hyp (n : ℕ) (a : ℕ → ℤ) :=
  a 0 % 2 ≠ 0 ∧ a n % 2 ≠ 0 ∧ (∑ i ∈ Finset.range (n+1), a i) % 2 ≠ 0
def Spec (k : ℕ) := ∀ n a, Hyp n a → (roots n a).Finite ∧ (roots n a).ncard = k
theorem noRoot (n : ℕ) (a : ℕ → ℤ) (h : Hyp n a) : roots n a = ∅ := by
  apply Set.eq_empty_iff_forall_notMem.mpr
  intro x hx
  change (∑ i ∈ Finset.range (n+1), (a i : ℚ)*x^(n-i)) = 0 at hx
  by_cases hn : n = 0
  · subst n
    simp at hx
    exact h.1 (by rw [hx]; decide)
  have cop : ¬ (x.num % 2 = 0 ∧ (x.den : ℤ) % 2 = 0) := by
    rintro ⟨hp,hq⟩
    have h1 : 2 ∣ x.num.natAbs := by omega
    have h2 : 2 ∣ x.den := by omega
    have := Nat.dvd_gcd h1 h2
    rw [x.reduced.gcd_eq_one] at this
    omega
  apply gold_solves n a ⟨by omega,h⟩ x.num x.den cop
  suffices (homEval n a x.num x.den : ℚ) = 0 by exact_mod_cast this
  rw [← mul_zero ((x.den : ℚ)^n), ← hx, Finset.mul_sum]
  unfold homEval
  push_cast
  apply Finset.sum_congr rfl
  intro i hi
  have le : i ≤ n := Nat.le_of_lt_succ (Finset.mem_range.mp hi)
  have den : (x.den : ℚ) ≠ 0 := by exact_mod_cast x.den_ne_zero
  conv_rhs => lhs; rw [← Nat.sub_add_cancel le, pow_add]
  conv_rhs => rhs; rhs; lhs; rw [← Rat.num_div_den x]
  rw [div_pow]
  field_simp
  ring
theorem solves : Spec template_ans := by
  intro n a h
  simp [noRoot n a h,template_ans]
theorem negative : ¬ Spec 1 := by
  intro h
  have H : Hyp 2 (fun _ => 1) := by norm_num [Hyp]
  have ht := (h 2 _ H).2
  simp [noRoot _ _ H] at ht
end P08
