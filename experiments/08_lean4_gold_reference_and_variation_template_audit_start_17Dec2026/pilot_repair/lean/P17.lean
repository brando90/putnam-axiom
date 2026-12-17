import Mathlib
namespace P17
-- In coordinates parallel to the base edges, (x,y) is the offset of the
-- top face center. All four upper vertices are on the lateral surface.
def corners (s r x y : ℝ) := ∀ u v : ℝ, u^2=1 → v^2=1 →
  (x+u*s/2)^2+(y+v*s/2)^2=r^2
def Spec (R h s : ℝ) := 0 < s ∧ s < h ∧ ∃ x y, corners s (R*(1-s/h)) x y
noncomputable def gold (R h : ℝ) := (h^2*Real.sqrt 2 - 2*R*h)/(h^2-2*R^2)
noncomputable def answer (R h : ℝ) := Real.sqrt 2*R*h/(h+Real.sqrt 2*R)
theorem diameter (s r x y : ℝ) (hs : 0<s) (c : corners s r x y) : s^2=2*r^2 := by
  have a := c 1 1 (by norm_num) (by norm_num)
  have b := c (-1) 1 (by norm_num) (by norm_num)
  have d := c 1 (-1) (by norm_num) (by norm_num)
  have hx : x=0 := by apply mul_left_cancel₀ hs.ne'; linarith
  have hy : y=0 := by apply mul_left_cancel₀ hs.ne'; linarith
  rw [hx,hy] at a
  linarith
theorem solves (R h : ℝ) (hr : 0<R) (hh : 0<h) : Spec R h (answer R h) := by
  have hs : Real.sqrt 2 ^2 = 2 := Real.sq_sqrt (by norm_num)
  unfold Spec answer
  refine ⟨by positivity, (div_lt_iff₀ (by positivity)).mpr (by nlinarith),0,0,?_⟩
  intro u v hu hv
  field_simp
  ring_nf
  rw [hu,hv,hs]
  norm_num [show Real.sqrt 2 ^3 = 2*Real.sqrt 2 by rw [pow_succ,hs], show Real.sqrt 2 ^4 = 4 by rw [show (4:ℕ)=2*2 by decide,pow_mul,hs]; norm_num]
  <;> ring
theorem unique (R h s : ℝ) (hr : 0<R) (hh : 0<h) (H : Spec R h s) : s=answer R h := by
  obtain ⟨hs,lt,x,y,c⟩ := H
  have d := diameter _ _ _ _ hs c
  have p : 0 < 1 - s/h := sub_pos.mpr ((div_lt_one hh).mpr lt)
  have eq : s = Real.sqrt 2 * (R*(1-s/h)) := by
    apply (pow_left_inj₀ hs.le (by positivity) (by decide : 2 ≠ 0)).mp
    rw [mul_pow,Real.sq_sqrt (by norm_num : (0:ℝ)≤2),d]
  unfold answer
  field_simp at eq ⊢
  linarith
theorem negative : ¬ Spec 284 28 (gold 284 28) := by
  intro h
  have e := unique _ _ _ (by norm_num) (by norm_num) h
  unfold gold answer at e
  norm_num at e
  field_simp at e
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2), Real.sqrt_nonneg 2]
end P17
