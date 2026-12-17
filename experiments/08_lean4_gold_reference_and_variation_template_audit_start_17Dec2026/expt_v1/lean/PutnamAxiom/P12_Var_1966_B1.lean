import Mathlib.Tactic

namespace PutnamAxiom.P12_Var_1966_B1

def template_ans (L : ℝ) : ℝ := 4 * L ^ 2
def buggy_generator_ans (L : ℝ) : ℝ := 4 * L

def square_vertices_side_sq_sum (L : ℝ) : ℝ :=
  L ^ 2 + L ^ 2 + L ^ 2 + L ^ 2

theorem witness : ∃ L : ℝ, L > 0 ∧ square_vertices_side_sq_sum L = template_ans L := by
  refine ⟨46, by norm_num, ?_⟩
  unfold square_vertices_side_sq_sum template_ans
  norm_num

theorem gold_solves_square_attains (L : ℝ) :
    square_vertices_side_sq_sum L = template_ans L := by
  unfold square_vertices_side_sq_sum template_ans
  ring

/-- For 1D projections dx_i ∈ [0, L] summing to ≤ 2*L, ∑ dx_i^2 ≤ L * ∑ dx_i ≤ 2 * L^2; summing x and y gives 4 * L^2. -/
theorem projection_bound (L : ℝ) (hL : L > 0) (n : ℕ) (dx dy : ℕ → ℝ)
    (hdx : ∀ i ∈ Finset.range n, 0 ≤ dx i ∧ dx i ≤ L)
    (hdy : ∀ i ∈ Finset.range n, 0 ≤ dy i ∧ dy i ≤ L)
    (hsumx : (∑ i ∈ Finset.range n, dx i) ≤ 2 * L)
    (hsumy : (∑ i ∈ Finset.range n, dy i) ≤ 2 * L) :
    (∑ i ∈ Finset.range n, (dx i ^ 2 + dy i ^ 2)) ≤ template_ans L := by
  have hx_sq : (∑ i ∈ Finset.range n, dx i ^ 2) ≤ (∑ i ∈ Finset.range n, L * dx i) := by
    apply Finset.sum_le_sum
    intro i hi
    rcases hdx i hi with ⟨h0, hle⟩
    nlinarith
  have hy_sq : (∑ i ∈ Finset.range n, dy i ^ 2) ≤ (∑ i ∈ Finset.range n, L * dy i) := by
    apply Finset.sum_le_sum
    intro i hi
    rcases hdy i hi with ⟨h0, hle⟩
    nlinarith
  rw [← Finset.mul_sum] at hx_sq hy_sq
  rw [Finset.sum_add_distrib]
  unfold template_ans
  nlinarith

/-- Refutes main & v5 key 184 for L = 46: the square itself has squared-side sum 8464 > 184! -/
theorem neg_control : square_vertices_side_sq_sum 46 > buggy_generator_ans 46 := by
  unfold square_vertices_side_sq_sum buggy_generator_ans
  norm_num

end PutnamAxiom.P12_Var_1966_B1
