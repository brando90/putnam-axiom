import Mathlib

namespace PA
-- @@core
noncomputable abbrev answer (P : Polynomial ℤ) (k : ℕ) : ℝ :=
  (k : ℝ) * ((k : ℝ) - 1) * (P.coeff 1 : ℝ) ^ ((k : ℤ) - 2) *
    (P.coeff 2 : ℝ)

theorem statement (P : Polynomial ℤ) (b : ℕ → ℝ)
    (hconstant : P.coeff 0 = 0)
    (hodd : Odd (P.coeff 1))
    (hseries : ∀ x : ℝ, HasSum (fun j : ℕ => b j * x ^ j)
      (Real.exp (P.eval₂ (Int.castRingHom ℝ) x))) :
    ∀ k : ℕ, b k = answer P k := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (P : Polynomial ℤ) (b : ℕ → ℝ),
    P.coeff 0 = 0 ∧ Odd (P.coeff 1) ∧
    ∀ x : ℝ, HasSum (fun j : ℕ => b j * x ^ j)
      (Real.exp (P.eval₂ (Int.castRingHom ℝ) x)) := by
  refine ⟨Polynomial.X, fun j => 1 / (Nat.factorial j : ℝ), ?_, ?_, ?_⟩
  · simp
  · simp
  · intro x
    simpa [div_eq_mul_inv, mul_comm, Real.exp_eq_exp_ℝ] using
      NormedSpace.expSeries_div_hasSum_exp ℝ x

end PA
