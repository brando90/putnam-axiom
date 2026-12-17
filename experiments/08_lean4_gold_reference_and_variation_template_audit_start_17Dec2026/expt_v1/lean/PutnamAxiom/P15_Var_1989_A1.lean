import Mathlib.Tactic
import Mathlib.Data.Nat.Prime.Basic

namespace PutnamAxiom.P15_Var_1989_A1

def altNum (B k : ℕ) : ℕ := ∑ j ∈ Finset.range (k + 1), B ^ (2 * j)

def template_ans (B : ℕ) : ℕ := if Nat.Prime (B ^ 2 + 1) then 1 else 0

theorem witness : ∃ B : ℕ, B ≥ 2 ∧ template_ans B = 1 := by
  refine ⟨10, by omega, ?_⟩
  unfold template_ans
  decide

theorem base10_solves : Nat.Prime (altNum 10 1) ∧ template_ans 10 = 1 := by
  unfold altNum template_ans
  decide

theorem k2_always_composite (B : ℕ) (hB : B ≥ 2) : ¬ Nat.Prime (altNum B 2) := by
  unfold altNum
  rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_one]
  have hfac : B ^ 0 + B ^ 2 + B ^ 4 = (B ^ 2 + B + 1) * (B ^ 2 - B + 1) := by
    have hle : B ≤ B ^ 2 := by nlinarith
    zify [hle]
    push_cast
    ring
  rw [show (2 * 0) = 0 by rfl, show (2 * 1) = 2 by rfl, show (2 * 2) = 4 by rfl, hfac]
  intro hp
  have hf1 : B ^ 2 + B + 1 > 1 := by nlinarith
  have hf2 : B ^ 2 - B + 1 > 1 := by
    have hle : B ≤ B ^ 2 := by nlinarith
    zify [hle]
    nlinarith
  have hdvd : (B ^ 2 + B + 1) ∣ (B ^ 2 + B + 1) * (B ^ 2 - B + 1) := dvd_mul_right _ _
  rcases hp.eq_one_or_self_of_dvd _ hdvd with h1 | hself
  · omega
  · have hmul1 : (B ^ 2 + B + 1) * 1 = (B ^ 2 + B + 1) * (B ^ 2 - B + 1) := by linarith
    have heq1 := Nat.eq_of_mul_eq_mul_left (by positivity) hmul1
    omega

/-- Every odd base B >= 3 has B^2 + 1 even and > 2, so N_1 = B^2 + 1 is also composite -> 0 primes! -/
theorem odd_base_zero_primes (B : ℕ) (hB : B ≥ 3) (hodd : B % 2 = 1) :
    ¬ Nat.Prime (B ^ 2 + 1) ∧ template_ans B = 0 := by
  have hnot : ¬ Nat.Prime (B ^ 2 + 1) := by
    intro hp
    have heven : 2 ∣ (B ^ 2 + 1) := by
      have hm : (B ^ 2 + 1) % 2 = 0 := by
        rw [Nat.add_mod, Nat.pow_mod, hodd]
      exact Nat.dvd_of_mod_eq_zero hm
    rcases hp.eq_one_or_self_of_dvd 2 heven with h1 | h2
    · omega
    · nlinarith
  exact ⟨hnot, by unfold template_ans; simp [hnot]⟩

theorem neg_control : template_ans 3 ≠ 1 := by
  unfold template_ans
  decide

end PutnamAxiom.P15_Var_1989_A1
