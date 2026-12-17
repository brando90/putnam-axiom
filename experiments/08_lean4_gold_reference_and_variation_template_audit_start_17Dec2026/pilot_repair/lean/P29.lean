import Mathlib

namespace P29
open Polynomial

def good (j : ℕ) : Prop :=
  0 < j ∧ ∀ (p : ℤ[X]) (k : ℤ), (2016 : ℤ) ∣ (derivative^[j] p).eval k

def Spec (j : ℕ) : Prop := IsLeast {d | good d} j

def gold : ℕ := 8
def wrong : ℕ := 7

theorem factorial_necessary (j : ℕ) (h : good j) : 2016 ∣ j.factorial := by
  have he := h.2 ((X - C (0 : ℤ)) ^ j) 0
  rw [iterate_derivative_X_sub_pow_self, eval_natCast] at he
  exact_mod_cast he

theorem solves : Spec gold := by
  constructor
  · refine ⟨by decide, ?_⟩
    intro p k
    obtain ⟨q, _, hq⟩ := exists_iterate_derivative_eq_factorial_smul p gold
    rw [hq, eval_smul, nsmul_eq_mul]
    exact dvd_mul_of_dvd_left (by decide : (2016 : ℤ) ∣ (Nat.factorial gold : ℤ)) _
  · intro j hj
    have hsmall : ∀ i < gold, ¬ 2016 ∣ Nat.factorial i := by decide
    exact le_of_not_gt fun hlt => hsmall j hlt (factorial_necessary j hj)

theorem witness : good 8 := solves.1

theorem negative : ¬ Spec wrong := by
  intro h
  exact (by decide : ¬ 2016 ∣ Nat.factorial wrong) (factorial_necessary wrong h.1)

end P29
