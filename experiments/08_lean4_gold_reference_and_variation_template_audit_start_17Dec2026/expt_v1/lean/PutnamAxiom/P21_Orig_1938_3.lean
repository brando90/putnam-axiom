import Mathlib.Tactic
import Mathlib.Data.Real.Sqrt

namespace PutnamAxiom.P21_Orig_1938_3

def v_sq (t : ℝ) : ℝ := (3 * t ^ 2 - 1) ^ 2 + (4 * t ^ 3 + 1) ^ 2
noncomputable def gold_local_max_speed : ℝ := Real.sqrt 2

theorem witness : v_sq 0 = gold_local_max_speed ^ 2 := by
  unfold v_sq gold_local_max_speed
  rw [Real.sq_sqrt (by norm_num)]
  norm_num

theorem local_max_at_zero (t : ℝ) (ht : |t| ≤ 1 / 4) : v_sq t ≤ gold_local_max_speed ^ 2 := by
  unfold v_sq gold_local_max_speed
  rw [Real.sq_sqrt (by norm_num)]
  rcases abs_le.mp ht with ⟨ht_lo, ht_hi⟩
  have ht2 : t ^ 2 ≤ 1 / 16 := by nlinarith
  have ht4 : t ^ 4 ≤ 1 / 256 := by nlinarith
  have hdiff : 2 - ((3 * t ^ 2 - 1) ^ 2 + (4 * t ^ 3 + 1) ^ 2) =
      t ^ 2 * (6 - 8 * t - 9 * t ^ 2 - 16 * t ^ 4) := by ring
  have hinner : 6 - 8 * t - 9 * t ^ 2 - 16 * t ^ 4 > 0 := by linarith
  have hprod : 0 ≤ t ^ 2 * (6 - 8 * t - 9 * t ^ 2 - 16 * t ^ 4) :=
    mul_nonneg (sq_nonneg t) (le_of_lt hinner)
  linarith

theorem no_global_max (M : ℝ) : ∃ t : ℝ, v_sq t > M := by
  set u := |M| + 2
  refine ⟨u, ?_⟩
  unfold v_sq
  have habs : |M| ≥ M := le_abs_self M
  have hu2 : u ≥ 2 := by simp only [u]; linarith [abs_nonneg M]
  have hu_sq : u ^ 2 ≥ 4 := by nlinarith
  have hu_cube : u ^ 3 ≥ 4 * u := by
    have : u ^ 3 = u ^ 2 * u := by ring
    nlinarith
  have hbase : 4 * u ^ 3 + 1 ≥ u := by linarith
  have h1 : (4 * u ^ 3 + 1) ^ 2 ≥ u ^ 2 := by nlinarith
  have h2 : u ^ 2 > M := by simp only [u]; nlinarith [abs_nonneg M]
  have h3 : (3 * u ^ 2 - 1) ^ 2 ≥ 0 := sq_nonneg _
  linarith

theorem neg_control_main_12 : v_sq 2 > 12 ^ 2 := by
  unfold v_sq; norm_num

end PutnamAxiom.P21_Orig_1938_3
