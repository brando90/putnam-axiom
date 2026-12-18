import Mathlib
open Real Finset

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1

/-- `f(x) = ∑_{k=1}^n a_k sin(kx)` with real coefficients and `n ≥ 1`. If `|f x| ≤ |sin x|` for every real `x`,
the largest possible value of `|a_1 + 2 a_2 + ⋯ + n a_n|` is `answer`. -/
theorem statement :
    IsGreatest
      {v : ℝ | ∃ n : ℕ, 1 ≤ n ∧ ∃ a : ℕ → ℝ,
        (∀ x : ℝ, |∑ k ∈ Finset.Icc 1 n, a k * Real.sin (k * x)| ≤ |Real.sin x|) ∧
        v = |∑ k ∈ Finset.Icc 1 n, (k : ℝ) * a k|}
      answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 1 ≤ n ∧ ∃ a : ℕ → ℝ,
    ∀ x : ℝ, |∑ k ∈ Finset.Icc 1 n, a k * Real.sin (k * x)| ≤ |Real.sin x| := by
  refine ⟨1, le_refl 1, fun _ => 0, fun x => ?_⟩
  simp

end PA
