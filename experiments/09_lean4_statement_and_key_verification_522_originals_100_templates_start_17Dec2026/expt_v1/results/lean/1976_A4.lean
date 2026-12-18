import Mathlib
open Polynomial

namespace PA

-- @@core
/-- The stored key: the sum of the roots `s ≠ r` of `P`, as a function of `r`. -/
noncomputable abbrev answer : ℂ → ℂ := fun r => (-r ^ 2 - 3 * r - 1) / (r * (r + 1))

theorem statement (a b c d : ℤ) (r : ℂ)
    (hP : r ^ 3 + (a : ℂ) * r ^ 2 + (b : ℂ) * r - 1 = 0)
    (hQ : (r + 1) ^ 3 + (c : ℂ) * (r + 1) ^ 2 + (d : ℂ) * (r + 1) + 1 = 0)
    (hirr : Irreducible (X ^ 3 + C (a : ℚ) * X ^ 2 + C (b : ℚ) * X - 1 : ℚ[X])) :
    {s : ℂ | s ^ 3 + (a : ℂ) * s ^ 2 + (b : ℂ) * s - 1 = 0 ∧ s ≠ r}
        = {-1 / (r + 1), -(r + 1) / r} ∧
    {s : ℂ | s ^ 3 + (a : ℂ) * s ^ 2 + (b : ℂ) * s - 1 = 0 ∧ s ≠ r}.Finite ∧
    (∑ᶠ s ∈ {s : ℂ | s ^ 3 + (a : ℂ) * s ^ 2 + (b : ℂ) * s - 1 = 0 ∧ s ≠ r}, s) = answer r := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (a b c d : ℤ) (r : ℂ),
    r ^ 3 + (a : ℂ) * r ^ 2 + (b : ℂ) * r - 1 = 0 ∧
    (r + 1) ^ 3 + (c : ℂ) * (r + 1) ^ 2 + (d : ℂ) * (r + 1) + 1 = 0 ∧
    Irreducible (X ^ 3 + C (a : ℚ) * X ^ 2 + C (b : ℚ) * X - 1 : ℚ[X]) := by
  -- P(x) = x^3 - 3x - 1, and P(y - 1) = y^3 - 3y^2 + 1, so (a,b,c,d) = (0,-3,-3,0)
  have hdeg : (0 : WithBot ℕ) < (X ^ 3 - C (3 : ℂ) * X - 1 : ℂ[X]).degree := by
    rw [show (X ^ 3 - C (3 : ℂ) * X - 1 : ℂ[X]).degree = 3 by compute_degree!]
    exact compareOfLessAndEq_eq_lt.mp rfl
  obtain ⟨r, hr⟩ := Complex.exists_root hdeg
  simp only [IsRoot, eval_sub, eval_pow, eval_X, eval_mul, eval_C, eval_one] at hr
  refine ⟨0, -3, -3, 0, r, ?_, ?_, ?_⟩
  · push_cast; linear_combination hr
  · push_cast; linear_combination hr
  · have hmon : (X ^ 3 + C ((0 : ℤ) : ℚ) * X ^ 2 + C ((-3 : ℤ) : ℚ) * X - 1 : ℚ[X]).Monic := by
      monicity!
    have hnd : (X ^ 3 + C ((0 : ℤ) : ℚ) * X ^ 2 + C ((-3 : ℤ) : ℚ) * X - 1 : ℚ[X]).natDegree = 3 := by
      compute_degree!
    rw [hmon.irreducible_iff_roots_eq_zero_of_degree_le_three (by omega) (by omega)]
    refine Multiset.eq_zero_of_forall_notMem fun q hq => ?_
    rw [mem_roots hmon.ne_zero] at hq
    simp only [IsRoot, eval_sub, eval_add, eval_pow, eval_X, eval_mul, eval_C, eval_one] at hq
    push_cast at hq
    have hm : (X ^ 3 - C (3 : ℤ) * X - 1 : ℤ[X]).Monic := by monicity!
    have hq' : aeval q (X ^ 3 - C (3 : ℤ) * X - 1 : ℤ[X]) = 0 := by
      simp only [map_sub, map_pow, aeval_X, map_mul, aeval_C, map_one]
      simp only [algebraMap_int_eq, eq_intCast, Int.cast_ofNat]
      linear_combination hq
    obtain ⟨n, hn⟩ := isInteger_of_is_root_of_monic hm hq'
    simp only [algebraMap_int_eq, eq_intCast] at hn
    subst hn
    have h1 : n ^ 3 - 3 * n - 1 = 0 := by
      have : ((n ^ 3 - 3 * n - 1 : ℤ) : ℚ) = 0 := by push_cast; linear_combination hq
      exact_mod_cast this
    have hdvd : n ∣ 1 := ⟨n ^ 2 - 3, by linear_combination -h1⟩
    rcases Int.isUnit_iff.mp (isUnit_of_dvd_one hdvd) with h | h <;> subst h <;> norm_num at h1
end PA
