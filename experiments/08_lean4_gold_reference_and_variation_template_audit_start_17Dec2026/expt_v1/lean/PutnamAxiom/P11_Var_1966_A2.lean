import Mathlib.Tactic

namespace PutnamAxiom.P11_Var_1966_A2

/-- Let u = p - a, v = p - b, w = p - c > 0 (positive in-touch lengths of any non-degenerate triangle).
    Inradius satisfies r^2 * (u + v + w) = u * v * w, so 1 / r^2 = (u + v + w) / (u * v * w) = 1/(u*v) + 1/(v*w) + 1/(w*u). -/
noncomputable def tri_expr (u v w : ℝ) : ℝ := 1 / u ^ 2 + 1 / v ^ 2 + 1 / w ^ 2
noncomputable def inv_inradius_sq (u v w : ℝ) : ℝ := (u + v + w) / (u * v * w)

theorem witness : ∃ u v w : ℝ, u > 0 ∧ v > 0 ∧ w > 0 ∧ tri_expr u v w = inv_inradius_sq u v w := by
  refine ⟨1, 1, 1, by norm_num, by norm_num, by norm_num, ?_⟩
  unfold tri_expr inv_inradius_sq
  norm_num

theorem lower_bound_solves (u v w : ℝ) (hu : u > 0) (hv : v > 0) (hw : w > 0) :
    tri_expr u v w ≥ inv_inradius_sq u v w := by
  unfold tri_expr inv_inradius_sq
  set x := 1 / u
  set y := 1 / v
  set z := 1 / w
  have hlhs : 1 / u ^ 2 + 1 / v ^ 2 + 1 / w ^ 2 = x ^ 2 + y ^ 2 + z ^ 2 := by
    simp [x, y, z, div_pow]
  have hrhs : (u + v + w) / (u * v * w) = x * y + y * z + z * x := by
    simp only [x, y, z]
    field_simp
    ring
  rw [hlhs, hrhs]
  have hsq : (x ^ 2 + y ^ 2 + z ^ 2) - (x * y + y * z + z * x) =
      ((x - y) ^ 2 + (y - z) ^ 2 + (z - x) ^ 2) / 2 := by ring
  have hnn : 0 ≤ ((x - y) ^ 2 + (y - z) ^ 2 + (z - x) ^ 2) / 2 := by positivity
  linarith

/-- Proves that for fixed inradius r = 1, tri_expr is unbounded above, refuting putnam1966.py's 'upper bound' wording! -/
theorem no_finite_upper_bound (M : ℝ) (hM : M > 0) :
    ∃ u v w : ℝ, u > 0 ∧ v > 0 ∧ w > 0 ∧ inv_inradius_sq u v w = 1 ∧ tri_expr u v w > M := by
  set eps := 1 / (Real.sqrt M + 1)
  have heps_pos : eps > 0 := by positivity
  -- Choose v = w such that (eps + 2*v) = eps * v^2, or simpler: choose u = eps, v = 2/eps, w = ...
  -- Actually: (u + v + w) = u * v * w <=> w * (u * v - 1) = u + v. Pick u = eps, v = 2 / eps -> u * v = 2, so w = eps + 2 / eps > 0!
  refine ⟨eps, 2 / eps, eps + 2 / eps, heps_pos, by positivity, by positivity, ?_, ?_⟩
  · unfold inv_inradius_sq
    have hne : eps ≠ 0 := ne_of_gt heps_pos
    field_simp
    ring
  · unfold tri_expr
    have h1 : 1 / eps ^ 2 = (Real.sqrt M + 1) ^ 2 := by
      simp only [eps]
      field_simp
    have h2 : (Real.sqrt M + 1) ^ 2 > M := by
      have hsq : Real.sqrt M ^ 2 = M := Real.sq_sqrt (le_of_lt hM)
      have hpos : Real.sqrt M ≥ 0 := Real.sqrt_nonneg M
      nlinarith
    have hv_nn : 0 ≤ 1 / (2 / eps) ^ 2 := by positivity
    have hw_nn : 0 ≤ 1 / (eps + 2 / eps) ^ 2 := by positivity
    linarith

theorem neg_control : ¬ (∀ u v w : ℝ, u > 0 → v > 0 → w > 0 → tri_expr u v w ≤ inv_inradius_sq u v w) := by
  intro h
  rcases no_finite_upper_bound 2 (by norm_num) with ⟨u, v, w, hu, hv, hw, hinv, hgt⟩
  have hle := h u v w hu hv hw
  linarith

end PutnamAxiom.P11_Var_1966_A2
