import Mathlib

/- 1974 A6. As in the solution, divisibility means n divides the value.
   Forward differences prove necessity for all integer polynomials.
   The descending factorial polynomial gives sufficiency even on negative inputs. -/
namespace P24
open Polynomial

def admissible (n k : ℕ) : Prop :=
  ∃ f : ℤ[X], f.Monic ∧ f.natDegree = k ∧ ∀ x : ℤ, (n : ℤ) ∣ f.eval x

def gold : ℕ := 25

def Spec (a : ℕ) : Prop :=
  (∀ n k : ℕ, 0 < n → (admissible n k ↔ n ∣ k.factorial)) ∧
  IsLeast {k | admissible 1000000 k} a

theorem differences (n : ℕ) (k : ℕ) (f : ℤ[X]) (hd : f.natDegree ≤ k)
    (hv : ∀ x : ℤ, (n : ℤ) ∣ f.eval x) : (n : ℤ) ∣ k.factorial * f.coeff k := by
  induction k generalizing f with
  | zero =>
    have h := hv 0
    rw [eq_C_of_natDegree_eq_zero (by omega : f.natDegree = 0), eval_C] at h
    simpa using h
  | succ k ih =>
    let g := taylor 1 f - f
    have hdeg : g.natDegree ≤ k := by
      apply natDegree_le_iff_coeff_eq_zero.mpr
      intro j hj
      dsimp [g]
      rw [coeff_sub]
      by_cases he : f.natDegree = j
      · rw [← he, coeff_taylor_natDegree, coeff_natDegree, sub_self]
      · have hlt : f.natDegree < j := by omega
        rw [coeff_eq_zero_of_natDegree_lt (by rw [natDegree_taylor]; exact hlt),
            coeff_eq_zero_of_natDegree_lt hlt, sub_self]
    have heval (x : ℤ) : (n : ℤ) ∣ g.eval x := by
      dsimp [g]
      rw [eval_sub, taylor_eval]
      exact dvd_sub (hv _) (hv _)
    have hc : g.coeff k = ((k : ℤ) + 1) * f.coeff (k + 1) := by
      have hlin : (hasseDeriv k f).natDegree ≤ 1 :=
        (natDegree_hasseDeriv_le f k).trans (by omega)
      dsimp [g]
      rw [coeff_sub, taylor_coeff, eq_X_add_C_of_natDegree_le_one hlin]
      simp only [eval_add, eval_mul, eval_C, eval_X, hasseDeriv_coeff, zero_add,
        Nat.choose_self, Nat.cast_one, one_mul, mul_one, add_sub_cancel_right]
      rw [Nat.add_comm 1 k, Nat.choose_succ_self_right, Nat.cast_add, Nat.cast_one]
    have h := ih g hdeg heval
    rw [hc] at h
    rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ, mul_comm _ (k.factorial : ℤ), mul_assoc]
    exact h

theorem criterion (n k : ℕ) : admissible n k ↔ n ∣ k.factorial := by
  constructor
  · rintro ⟨f, hm, hd, hv⟩
    have h := differences n k f hd.le hv
    rw [← hd, hm.coeff_natDegree, mul_one] at h
    rw [← hd]
    exact_mod_cast h
  · intro h
    refine ⟨descPochhammer ℤ k, monic_descPochhammer ℤ k, descPochhammer_natDegree ℤ k, ?_⟩
    intro x
    rw [eval_eq_smeval, Ring.descPochhammer_eq_factorial_smul_choose, nsmul_eq_mul]
    exact dvd_mul_of_dvd_left (by exact_mod_cast h) _

theorem solves : Spec gold := by
  refine ⟨fun n k _ => criterion n k, (criterion _ _).mpr (by decide), ?_⟩
  intro k hk
  have h := (criterion 1000000 k).mp hk
  have hsmall : ∀ j < 25, ¬ 1000000 ∣ Nat.factorial j := by decide
  exact le_of_not_gt fun hlt => hsmall k hlt h

theorem witness : admissible 1000000 25 := solves.2.1

def wrong : ℕ := 24

theorem negative : ¬ Spec wrong := by
  intro h
  exact (by decide : ¬ 1000000 ∣ Nat.factorial wrong) ((criterion _ _).mp h.2.1)

end P24
