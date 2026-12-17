import Mathlib.Tactic

namespace PutnamAxiom.P27_Orig_1996_A2

def OnCircle1 (x1 y1 : ℝ) : Prop := x1 ^ 2 + y1 ^ 2 = 1 ^ 2
def OnCircle2 (x2 y2 : ℝ) : Prop := (x2 - 10) ^ 2 + y2 ^ 2 = 3 ^ 2

noncomputable def midpointDistSqFromCenter (x1 y1 x2 y2 : ℝ) : ℝ :=
  ((x1 + x2) / 2 - 5) ^ 2 + ((y1 + y2) / 2) ^ 2

def inner_rad : ℝ := 1
def outer_rad : ℝ := 2
noncomputable def gold_diff : ℝ := outer_rad - inner_rad

/-- Every midpoint M of X ∈ C1, Y ∈ C2 satisfies 1^2 <= |M - (5,0)|^2 <= 2^2 by Cauchy-Schwarz. -/
theorem annulus_bounds (x1 y1 x2 y2 : ℝ) (h1 : OnCircle1 x1 y1) (h2 : OnCircle2 x2 y2) :
    inner_rad ^ 2 ≤ midpointDistSqFromCenter x1 y1 x2 y2 ∧
    midpointDistSqFromCenter x1 y1 x2 y2 ≤ outer_rad ^ 2 := by
  unfold OnCircle1 OnCircle2 midpointDistSqFromCenter inner_rad outer_rad at *
  set u2 := x2 - 10
  have hu2 : u2 ^ 2 + y2 ^ 2 = 9 := by nlinarith
  have h1' : x1 ^ 2 + y1 ^ 2 = 1 := by nlinarith
  have hcs_diff : (x1 * y2 - y1 * u2) ^ 2 ≥ 0 := sq_nonneg _
  have hprod : (x1 * u2 + y1 * y2) ^ 2 ≤ 9 := by nlinarith
  rcases abs_le.mp (by
    rw [← sq_le_sq₀ (abs_nonneg _) (by norm_num), sq_abs]
    linarith : |x1 * u2 + y1 * y2| ≤ 3) with ⟨hlo, hhi⟩
  have hexp : ((x1 + x2) / 2 - 5) ^ 2 + ((y1 + y2) / 2) ^ 2 =
      (x1 ^ 2 + y1 ^ 2 + (u2 ^ 2 + y2 ^ 2) + 2 * (x1 * u2 + y1 * y2)) / 4 := by
    simp only [u2]; ring
  rw [hexp, h1', hu2]
  constructor <;> linarith

theorem bounds_attained :
    (OnCircle1 (-1) 0 ∧ OnCircle2 13 0 ∧ midpointDistSqFromCenter (-1) 0 13 0 = inner_rad ^ 2) ∧
    (OnCircle1 1 0 ∧ OnCircle2 13 0 ∧ midpointDistSqFromCenter 1 0 13 0 = outer_rad ^ 2) := by
  unfold OnCircle1 OnCircle2 midpointDistSqFromCenter inner_rad outer_rad
  norm_num

theorem gold_solves : gold_diff = 1 := by
  unfold gold_diff outer_rad inner_rad; norm_num

theorem witness : ∃ d : ℝ, d = outer_rad - inner_rad ∧ d = 1 :=
  ⟨gold_diff, rfl, gold_solves⟩

theorem neg_control_main_2 : gold_diff ≠ 2 := by
  rw [gold_solves]; norm_num

end PutnamAxiom.P27_Orig_1996_A2
