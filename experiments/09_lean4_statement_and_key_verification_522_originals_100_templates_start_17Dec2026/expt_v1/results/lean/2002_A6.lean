import Mathlib

namespace PA

-- @@core
/-- The answer: the set of bases `b ≥ 2` for which the series converges. -/
noncomputable abbrev answer : Set ℕ := {2}

/-- For every base `b ≥ 2` and every real-valued `f` satisfying the problem's recursion
(`f 1 = 1`, `f 2 = 2`, `f n = n * f d` for `n ≥ 3` with `d` the number of base-`b` digits of `n`),
the series `∑_{n ≥ 1} 1 / f n` converges iff `b ∈ answer`. -/
theorem statement :
    ∀ b : ℕ, 2 ≤ b → ∀ f : ℕ → ℝ, f 1 = 1 → f 2 = 2 →
      (∀ n : ℕ, 3 ≤ n → f n = (n : ℝ) * f (Nat.digits b n).length) →
      (Summable (fun n : ℕ => 1 / f (n + 1)) ↔ b ∈ answer) := by
  sorry

-- @@nonvac
lemma digits_len_lt (b n : ℕ) (hb : 2 ≤ b) (hn : 3 ≤ n) : (Nat.digits b n).length < n := by
  have h1 : n < b ^ (n - 1) := by
    have h2 : n < 2 ^ (n - 1) := by
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 3 := ⟨n - 3, by omega⟩
      induction k with
      | zero => norm_num
      | succ k ih =>
        have : k + 3 < 2 ^ (k + 3 - 1) := ih (by omega)
        rw [show k + 1 + 3 - 1 = (k + 3 - 1) + 1 by omega, pow_succ]
        omega
    exact lt_of_lt_of_le h2 (Nat.pow_le_pow_left hb _)
  have h3 : (Nat.digits b n).length ≤ n - 1 :=
    (Nat.digits_length_le_iff (b := b) (k := n - 1) (by omega) n).mpr h1
  omega

noncomputable def fw (b : ℕ) (hb : 2 ≤ b) : ℕ → ℝ
  | n =>
    if h : 3 ≤ n then
      have : (Nat.digits b n).length < n := digits_len_lt b n hb h
      (n : ℝ) * fw b hb (Nat.digits b n).length
    else (n : ℝ)

theorem nonvacuity : ∃ b : ℕ, ∃ f : ℕ → ℝ, 2 ≤ b ∧ f 1 = 1 ∧ f 2 = 2 ∧
    (∀ n : ℕ, 3 ≤ n → f n = (n : ℝ) * f (Nat.digits b n).length) := by
  refine ⟨2, fw 2 le_rfl, le_rfl, ?_, ?_, ?_⟩
  · rw [fw]; simp
  · rw [fw]; simp
  · intro n hn
    rw [fw, dif_pos hn]

end PA
