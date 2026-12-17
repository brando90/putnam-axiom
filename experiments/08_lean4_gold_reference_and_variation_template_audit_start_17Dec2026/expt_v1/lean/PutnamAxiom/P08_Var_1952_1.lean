import Mathlib.Tactic

namespace PutnamAxiom.P08_Var_1952_1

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

theorem neg_control : ∃ (n : ℕ) (a : ℕ → ℤ), OddPolyHyp n a ∧ ¬ (∃ p q : ℤ, ¬ (p % 2 = 0 ∧ q % 2 = 0) ∧ homEval n a p q = 0) := by
  refine ⟨2, fun _ => 1, ?_, ?_⟩
  · unfold OddPolyHyp; norm_num
  · rintro ⟨p, q, hcop, hz⟩
    exact gold_solves 2 (fun _ => 1) (by unfold OddPolyHyp; norm_num) p q hcop hz

end PutnamAxiom.P08_Var_1952_1
