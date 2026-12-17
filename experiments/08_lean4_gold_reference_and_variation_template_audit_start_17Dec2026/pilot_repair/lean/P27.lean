import Mathlib.Tactic

namespace P27

def OnCircle1 (x1 y1 : ℝ) : Prop := x1 ^ 2 + y1 ^ 2 = 1 ^ 2
def OnCircle2 (x2 y2 : ℝ) : Prop := (x2 - 10) ^ 2 + y2 ^ 2 = 3 ^ 2

noncomputable def midpointDistSqFromCenter (x1 y1 x2 y2 : ℝ) : ℝ :=
  ((x1 + x2) / 2 - 5) ^ 2 + ((y1 + y2) / 2) ^ 2

def inner_rad : ℝ := 1
def outer_rad : ℝ := 2
-- Bounds and witnesses from expt_v1. Work in coordinates along the line of centers.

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

def radii : Set ℝ := {r | 0 ≤ r ∧ ∃ x y u v : ℝ,
  OnCircle1 x y ∧ OnCircle2 u v ∧ midpointDistSqFromCenter x y u v = r ^ 2}

def Spec (a : ℝ) : Prop :=
  ∃ l h, IsLeast radii l ∧ IsGreatest radii h ∧ |h - l| = a

def gold : ℝ := 2
def wrong : ℝ := 3

theorem coverage : radii = Set.Icc (1 : ℝ) 2 := by
  ext r
  constructor
  · rintro ⟨hr, x, y, u, v, hx, hu, he⟩
    have h := annulus_bounds x y u v hx hu
    rw [he] at h
    unfold inner_rad outer_rad at h
    constructor <;> nlinarith [h.1, h.2]
  · rintro ⟨hl, hu⟩
    let x := (4*r^2-10)/6
    have hx : -1 ≤ x ∧ x ≤ 1 := by unfold x; constructor <;> nlinarith
    have hs : Real.sqrt (1-x^2) ^ 2 = 1-x^2 := Real.sq_sqrt (by nlinarith [hx.1, hx.2])
    refine ⟨by linarith, x, Real.sqrt (1-x^2), 13, 0, ?_, ?_, ?_⟩
    · unfold OnCircle1; rw [hs]; ring
    · unfold OnCircle2; norm_num
    · unfold midpointDistSqFromCenter
      have hxx : 6*x = 4*r^2-10 := by unfold x; ring
      nlinarith

theorem witness : 1 ∈ radii ∧ 2 ∈ radii := by rw [coverage]; norm_num

theorem unique (a : ℝ) (h : Spec a) : a = 1 := by
  obtain ⟨l, u, hl, hu, he⟩ := h
  have h1 := hl.2 witness.1
  have h2 := hu.2 witness.2
  rw [coverage] at hl hu
  have el : l = 1 := le_antisymm h1 hl.1.1
  have eu : u = 2 := le_antisymm hu.1.2 h2
  rw [← he, el, eu]
  norm_num

theorem corrected : Spec 1 := by
  unfold Spec
  rw [coverage]
  exact ⟨1, 2, isLeast_Icc (by norm_num), isGreatest_Icc (by norm_num), by norm_num⟩

theorem refutes : ¬ Spec gold := fun h => (by norm_num [gold] : gold ≠ 1) (unique _ h)
theorem negative : ¬ Spec wrong := fun h => (by norm_num [wrong] : wrong ≠ 1) (unique _ h)

end P27
