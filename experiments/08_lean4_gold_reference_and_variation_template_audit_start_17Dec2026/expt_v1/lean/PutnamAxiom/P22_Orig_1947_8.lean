import Mathlib.Tactic

namespace PutnamAxiom.P22_Orig_1947_8

noncomputable def gold_lub (M : ℝ) (n : ℕ) : ℝ := M / (2 * (n : ℝ))
noncomputable def buggy_main_bound (M : ℝ) (n : ℕ) : ℝ := M / (n : ℝ)

/-- Exact Riemann-sum error for f(x) = M * x: ∫_0^1 M*x dx = M/2, right Riemann sum = (M/n^2) * ∑_{k=1}^n k = M*(n+1)/(2*n). -/
noncomputable def linear_riemann_err (M : ℝ) (n : ℕ) : ℝ :=
  |M / 2 - (1 / (n : ℝ)) * ∑ k ∈ Finset.Icc 1 n, M * ((k : ℝ) / (n : ℝ))|

lemma sum_icc_one_to_n (n : ℕ) : (∑ k ∈ Finset.Icc 1 n, (k : ℝ)) = (n : ℝ) * ((n : ℝ) + 1) / 2 := by
  induction n with
  | zero => simp
  | succ m ih =>
    have hsplit : Finset.Icc 1 (m + 1) = insert (m + 1) (Finset.Icc 1 m) := by
      ext k; simp; omega
    have hnot : (m + 1) ∉ Finset.Icc 1 m := by simp
    rw [hsplit, Finset.sum_insert hnot, ih]
    push_cast
    ring

theorem linear_attains_lub (M : ℝ) (hM : M > 0) (n : ℕ) (hn : n ≥ 1) :
    linear_riemann_err M n = gold_lub M n := by
  have hnr : (n : ℝ) > 0 := by exact_mod_cast hn
  unfold linear_riemann_err gold_lub
  have hsum : (∑ k ∈ Finset.Icc 1 n, M * ((k : ℝ) / (n : ℝ))) =
      (M / (n : ℝ)) * ∑ k ∈ Finset.Icc 1 n, (k : ℝ) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro k _; ring
  rw [hsum, sum_icc_one_to_n]
  have hinside : M / 2 - 1 / (n : ℝ) * (M / (n : ℝ) * ((n : ℝ) * ((n : ℝ) + 1) / 2)) =
      -(M / (2 * (n : ℝ))) := by
    field_simp
    ring
  rw [hinside, abs_neg, abs_of_pos (by positivity)]

/-- Summing the exact subinterval Lipschitz bound ∫_{(k-1)/n}^{k/n} M*(k/n - x) dx = M / (2 * n^2) over n subintervals yields M / (2*n). -/
theorem subinterval_sum_eq (M : ℝ) (n : ℕ) (hn : n ≥ 1) :
    (∑ _k ∈ Finset.range n, (M / (2 * (n : ℝ) ^ 2))) = gold_lub M n := by
  have hnr : (n : ℝ) ≠ 0 := by exact_mod_cast (by omega : n ≠ 0)
  unfold gold_lub
  simp
  field_simp
  ring

theorem witness : ∃ M : ℝ, M > 0 ∧ linear_riemann_err M 4 = gold_lub M 4 :=
  ⟨2, by norm_num, linear_attains_lub 2 (by norm_num) 4 (by omega)⟩

theorem neg_control_main_loose (M : ℝ) (hM : M > 0) (n : ℕ) (hn : n ≥ 1) :
    gold_lub M n < buggy_main_bound M n := by
  unfold gold_lub buggy_main_bound
  have hnr : (n : ℝ) > 0 := by exact_mod_cast hn
  have hdiff : M / (n : ℝ) - M / (2 * (n : ℝ)) = M / (2 * (n : ℝ)) := by field_simp; ring
  have hpos : M / (2 * (n : ℝ)) > 0 := by positivity
  linarith

end PutnamAxiom.P22_Orig_1947_8
