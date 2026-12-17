import Mathlib.Tactic

namespace PutnamAxiom.Alt_P01_1938_11

/-- Second formalization using Cartesian endpoint (x1, y1) on y^2 = 2*k*x with y1 != 0:
    curve slope dy/dx = k/y1, normal slope = -y1/k, normal chord meets parabola again at y2 = -y1 - 2*k^2/y1! -/
def AltNormalChordSpec (k min_sq : ℝ) : Prop :=
  k ≠ 0 ∧
  (∀ y1 : ℝ, y1 ≠ 0 →
    let y2 := -y1 - 2 * k ^ 2 / y1
    let x1 := y1 ^ 2 / (2 * k)
    let x2 := y2 ^ 2 / (2 * k)
    (x2 - x1) ^ 2 + (y2 - y1) ^ 2 ≥ min_sq) ∧
  (∃ y1 : ℝ, y1 ≠ 0 ∧
    let y2 := -y1 - 2 * k ^ 2 / y1
    let x1 := y1 ^ 2 / (2 * k)
    let x2 := y2 ^ 2 / (2 * k)
    (x2 - x1) ^ 2 + (y2 - y1) ^ 2 = min_sq)

theorem alt_accepts_gold (k : ℝ) (hk : k ≠ 0) : AltNormalChordSpec k (27 * k ^ 2) := by
  refine ⟨hk, ?_, ?_⟩
  · intro y1 hy1
    dsimp only
    have hy1_sq : y1 ^ 2 > 0 := sq_pos_of_ne_zero hy1
    have hk_sq : k ^ 2 > 0 := sq_pos_of_ne_zero hk
    have hrew : ((-y1 - 2 * k ^ 2 / y1) ^ 2 / (2 * k) - y1 ^ 2 / (2 * k)) ^ 2 +
        (-y1 - 2 * k ^ 2 / y1 - y1) ^ 2 - 27 * k ^ 2 =
        (y1 ^ 2 - 2 * k ^ 2) ^ 2 * (4 * y1 ^ 2 + k ^ 2) / (k ^ 2 * y1 ^ 4) * k ^ 2 := by
      field_simp; ring
    have hnn : 0 ≤ (y1 ^ 2 - 2 * k ^ 2) ^ 2 * (4 * y1 ^ 2 + k ^ 2) / (k ^ 2 * y1 ^ 4) * k ^ 2 := by positivity
    linarith
  · refine ⟨Real.sqrt 2 * k, mul_ne_zero (ne_of_gt (Real.sqrt_pos.mpr (by norm_num))) hk, ?_⟩
    dsimp only
    have hs2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have hne : Real.sqrt 2 ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (by norm_num))
    have hy1_sq : (Real.sqrt 2 * k) ^ 2 = 2 * k ^ 2 := by rw [mul_pow, hs2]
    have hy2_val : -(Real.sqrt 2 * k) - 2 * k ^ 2 / (Real.sqrt 2 * k) = -2 * (Real.sqrt 2 * k) := by
      field_simp
      nlinarith
    have hy2_sq : (-2 * (Real.sqrt 2 * k)) ^ 2 = 8 * k ^ 2 := by
      have : (-2 * (Real.sqrt 2 * k)) ^ 2 = 4 * (Real.sqrt 2 * k) ^ 2 := by ring
      rw [this, hy1_sq]; ring
    rw [hy2_val, hy2_sq, hy1_sq]
    have hdiff : (-2 * (Real.sqrt 2 * k) - Real.sqrt 2 * k) ^ 2 = 9 * (Real.sqrt 2 * k) ^ 2 := by ring
    rw [hdiff, hy1_sq]
    field_simp
    ring

theorem alt_witness : AltNormalChordSpec 5 (27 * 5 ^ 2) := alt_accepts_gold 5 (by norm_num)

theorem alt_rejects_wrong : ¬ AltNormalChordSpec 5 (27 * 1 ^ 2) := by
  intro h
  rcases h.2.2 with ⟨y1, hy1, heq⟩
  have hge := (alt_accepts_gold 5 (by norm_num)).2.1 y1 hy1
  linarith

end PutnamAxiom.Alt_P01_1938_11
