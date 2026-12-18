import Mathlib

open Finset

namespace PA

-- @@core

/-- The reference key: the maximum value of `S`. -/
noncomputable abbrev answer : ℝ := 2 / 3

/-- `a k` encodes `a_{k+1}`; the `n`-th summand (0-indexed) is
`(n+1)/2^(n+1) * (a_1 ⋯ a_{n+1})^{1/(n+1)}`. -/
noncomputable def term (a : ℕ → ℝ) (n : ℕ) : ℝ :=
  ((n : ℝ) + 1) / 2 ^ (n + 1) * (∏ i ∈ range (n + 1), a i) ^ (1 / ((n : ℝ) + 1))

theorem statement :
    IsGreatest
      {S : ℝ | ∃ a : ℕ → ℝ, (∀ k, 0 ≤ a k) ∧ HasSum a 1 ∧ HasSum (term a) S}
      answer := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a : ℕ → ℝ, ∃ S : ℝ, (∀ k, 0 ≤ a k) ∧ HasSum a 1 ∧ HasSum (term a) S := by
  refine ⟨fun k => if k = 0 then 1 else 0, 1 / 2, ?_, ?_, ?_⟩
  · intro k
    show (0 : ℝ) ≤ if k = 0 then 1 else 0
    split_ifs <;> norm_num
  · simpa using (hasSum_ite_eq (0 : ℕ) (1 : ℝ))
  · have h : ∀ n, n ≠ 0 → term (fun k => if k = 0 then (1 : ℝ) else 0) n = 0 := by
      intro n hn
      unfold term
      have hp : (∏ i ∈ range (n + 1), (if i = 0 then (1 : ℝ) else 0)) = 0 := by
        apply Finset.prod_eq_zero (i := 1)
        · simp; omega
        · simp
      rw [hp, Real.zero_rpow]
      · simp
      · positivity
    have h0 : term (fun k => if k = 0 then (1 : ℝ) else 0) 0 = 1 / 2 := by
      unfold term; norm_num
    rw [← h0]
    exact hasSum_single 0 h

end PA
