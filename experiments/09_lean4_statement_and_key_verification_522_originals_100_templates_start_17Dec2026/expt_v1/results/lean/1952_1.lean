import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 0

theorem statement (n : ℕ) (a : ℕ → ℤ) (f : Polynomial ℤ)
    (hf : f = ∑ i ∈ Finset.range (n + 1), Polynomial.C (a i) * Polynomial.X ^ (n - i))
    (hdeg : f.degree = (n : WithBot ℕ))
    (ha0 : Odd (a 0))
    (han : Odd (a n))
    (hf1 : Odd (Polynomial.eval 1 f)) :
    {x : ℚ | Polynomial.aeval x f = 0}.Finite ∧
      {x : ℚ | Polynomial.aeval x f = 0}.ncard = answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (n : ℕ) (a : ℕ → ℤ) (f : Polynomial ℤ),
      f = ∑ i ∈ Finset.range (n + 1), Polynomial.C (a i) * Polynomial.X ^ (n - i) ∧
      f.degree = (n : WithBot ℕ) ∧
      Odd (a 0) ∧
      Odd (a n) ∧
      Odd (Polynomial.eval 1 f) := by
  refine ⟨2, fun _ => 1, Polynomial.X ^ 2 + Polynomial.X + 1, ?_, ?_, ?_, ?_, ?_⟩
  · rw [Finset.sum_range_succ, show Finset.range 2 = Finset.range (1 + 1) from rfl,
      Finset.sum_range_succ, Finset.sum_range_one]
    change (Polynomial.X ^ 2 + Polynomial.X + 1 : Polynomial ℤ) =
      (Polynomial.C (1 : ℤ) * Polynomial.X ^ 2 + Polynomial.C (1 : ℤ) * Polynomial.X ^ 1) +
        Polynomial.C (1 : ℤ) * Polynomial.X ^ 0
    simp only [map_one, one_mul, pow_one, pow_zero]
  · have hdeg2 : (Polynomial.X ^ 2 : Polynomial ℤ).degree = ((2 : ℕ) : WithBot ℕ) := by simp
    have hdeg1 : (Polynomial.X : Polynomial ℤ).degree = ((1 : ℕ) : WithBot ℕ) := by simp
    have hdeg0 : (1 : Polynomial ℤ).degree = ((0 : ℕ) : WithBot ℕ) := by simp
    have hdeg21 :
        (Polynomial.X ^ 2 + Polynomial.X : Polynomial ℤ).degree = ((2 : ℕ) : WithBot ℕ) := by
      rw [Polynomial.degree_add_eq_left_of_degree_lt]
      · exact hdeg2
      · rw [hdeg1, hdeg2]
        exact WithBot.coe_lt_coe.mpr (by omega)
    rw [Polynomial.degree_add_eq_left_of_degree_lt]
    · exact hdeg21
    · rw [hdeg0, hdeg21]
      exact WithBot.coe_lt_coe.mpr (by omega)
  · exact ⟨0, by norm_num⟩
  · exact ⟨0, by norm_num⟩
  · refine ⟨1, ?_⟩
    simp only [Polynomial.eval_add, Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_one]
    norm_num

end PA
