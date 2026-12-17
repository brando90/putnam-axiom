import Mathlib
namespace P01
-- A normal chord is perpendicular to a tangent, i.e. parallel to
-- the gradient (-k,y) of half the implicit equation.
def normal (k x y X Y : ℝ) : Prop :=
  y^2=2*k*x ∧ Y^2=2*k*X ∧ (x≠X ∨ y≠Y) ∧ (X-x)*y+(Y-y)*k=0
def Spec (k L : ℝ) := IsLeast {d : ℝ | ∃ x y X Y : ℝ, normal k x y X Y ∧
  d = Real.sqrt ((X-x)^2+(Y-y)^2)} L
noncomputable def gold (k : ℝ) := 3*Real.sqrt 3*|k|
theorem collision (x y : ℝ) : y^2=2*y*x ↔ y=0 ∨ y=2*x := by
  rw [← sub_eq_zero,show y^2-2*y*x=y*(y-2*x) by ring,mul_eq_zero,sub_eq_zero]
theorem bound (k x y X Y : ℝ) (hk : k ≠ 0) (h : normal k x y X Y) :
    27*k^2 ≤ (X-x)^2+(Y-y)^2 := by
  obtain ⟨a,b,ne,c⟩ := h
  have hy : Y-y ≠ 0 := by
    intro e
    have he : Y=y := sub_eq_zero.mp e
    have hx : x=X := by
      apply mul_left_cancel₀ (show 2*k ≠ 0 by positivity)
      rw [← a,← b,he]
    exact ne.elim (fun h => h hx) (fun h => h he.symm)
  have t : (Y+y)*y+2*k^2=0 := by
    apply mul_left_cancel₀ hy
    linear_combination y*b-y*a+2*k*c
  have h0 : y ≠ 0 := by intro e; rw [e] at t; nlinarith [sq_pos_of_ne_zero hk]
  have dx : X-x = 2*k*(y^2+k^2)/y^2 := by
    rw [eq_div_iff (pow_ne_zero 2 h0)]
    linear_combination y*c-k*t
  have dy : Y-y = -2*(y^2+k^2)/y := by
    rw [eq_div_iff h0]
    linear_combination t
  rw [dx,dy]
  have H : 0 ≤ (y^2-2*k^2)^2*(4*y^2+k^2) := by positivity
  apply le_of_sub_nonneg
  convert div_nonneg H (show 0 ≤ y^4 by positivity) using 1
  field_simp
  <;> ring
theorem solves (k : ℝ) (hk : k ≠ 0) : Spec k (gold k) := by
  have g : (gold k)^2 = 27*k^2 := by
    simp only [gold,mul_pow,sq_abs,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)]; ring
  constructor
  · let y := k * Real.sqrt 2
    have e : y^2=2*k^2 := by unfold y; rw [mul_pow,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]; ring
    refine ⟨k,y,4*k,-2*y,⟨by linarith,by nlinarith,.inl (by intro h; apply hk; linarith),by ring⟩,?_⟩
    rw [show (4*k-k)^2+(-2*y-y)^2=(gold k)^2 by nlinarith,Real.sqrt_sq (by unfold gold; positivity)]
  · rintro z ⟨x,y,X,Y,h,rfl⟩
    exact (Real.le_sqrt (by unfold gold; positivity) (by positivity)).mpr (g.le.trans (bound _ _ _ _ _ hk h))
theorem negative : ¬ Spec 5 (gold 1) := by
  intro h
  have := IsLeast.unique h (solves 5 (by norm_num))
  norm_num [gold] at this

end P01
