import Mathlib

namespace PA
-- @@core
/-- Proposed key: `b k = ∑_{m₁+2m₂+⋯+n mₙ = k} ∏_j a_j^{m_j} / m_j!`, with `n = natDegree P`,
`a_j = P.coeff j`, and the sum over all tuples `m : Fin n → ℕ` of the given weighted total. -/
noncomputable abbrev answer (P : Polynomial ℤ) (k : ℕ) : ℝ :=
  ∑ m ∈ (Fintype.piFinset fun _ : Fin P.natDegree => Finset.range (k + 1)).filter
      (fun m => ∑ j : Fin P.natDegree, (j.val + 1) * m j = k),
    ∏ j : Fin P.natDegree, ((P.coeff (j.val + 1) : ℝ) ^ (m j)) / ((m j).factorial : ℝ)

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
