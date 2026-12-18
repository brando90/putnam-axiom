import Mathlib

namespace PA

-- @@core
/-- The distribution of `X` is `p : ℕ → ℝ` with `p n = P(X = n)`. -/
noncomputable abbrev answer : ℝ := 1 / 3

theorem statement :
    IsLeast {a : ℝ | ∃ p : ℕ → ℝ, (∀ n, 0 ≤ p n) ∧ HasSum p 1 ∧
      HasSum (fun n : ℕ => (n : ℝ) * p n) 1 ∧
      HasSum (fun n : ℕ => (n : ℝ) ^ 2 * p n) 2 ∧
      HasSum (fun n : ℕ => (n : ℝ) ^ 3 * p n) 5 ∧
      p 0 = a} answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ → ℝ, (∀ n, 0 ≤ p n) ∧ HasSum p 1 ∧
      HasSum (fun n : ℕ => (n : ℝ) * p n) 1 ∧
      HasSum (fun n : ℕ => (n : ℝ) ^ 2 * p n) 2 ∧
      HasSum (fun n : ℕ => (n : ℝ) ^ 3 * p n) 5 := by
  let p : ℕ → ℝ := fun n => if n = 0 then 1/3 else if n = 1 then 1/2 else if n = 3 then 1/6 else 0
  have hz : ∀ n ∉ ({0, 1, 2, 3} : Finset ℕ), p n = 0 := by
    intro n hn
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hn
    simp [p, hn.1, hn.2.1, hn.2.2.2]
  refine ⟨p, ?_, ?_, ?_, ?_, ?_⟩
  · intro n; simp only [p]; split_ifs <;> norm_num
  · have h := hasSum_sum_of_ne_finset_zero hz
    convert h using 1
    simp [p, Finset.sum_insert]; norm_num
  · have h := hasSum_sum_of_ne_finset_zero (s := ({0, 1, 2, 3} : Finset ℕ)) (f := fun n : ℕ => (n : ℝ) * p n)
      (fun n hn => by simp [hz n hn])
    convert h using 1
    simp [p, Finset.sum_insert]; norm_num
  · have h := hasSum_sum_of_ne_finset_zero (s := ({0, 1, 2, 3} : Finset ℕ)) (f := fun n : ℕ => (n : ℝ) ^ 2 * p n)
      (fun n hn => by simp [hz n hn])
    convert h using 1
    simp [p, Finset.sum_insert]; norm_num
  · have h := hasSum_sum_of_ne_finset_zero (s := ({0, 1, 2, 3} : Finset ℕ)) (f := fun n : ℕ => (n : ℝ) ^ 3 * p n)
      (fun n hn => by simp [hz n hn])
    convert h using 1
    simp [p, Finset.sum_insert]; norm_num

end PA
