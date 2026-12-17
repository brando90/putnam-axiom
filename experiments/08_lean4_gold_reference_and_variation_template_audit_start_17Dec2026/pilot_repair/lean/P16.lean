import Mathlib
namespace P16
noncomputable section
def curve (a b x : ℝ) := a*x-b*x^3
-- Signed area zero up to the second crossing is equality of the two
-- unsigned areas because of the two explicit sign conditions.
def Spec (a b v : ℝ) := 0<v ∧ ∃ u w : ℝ, 0<u ∧ u<w ∧
  curve a b u=v ∧ curve a b w=v ∧
  (∀ x ∈ Set.Ioo (0:ℝ) u, curve a b x < v) ∧
  (∀ x ∈ Set.Ioo u w, v < curve a b x) ∧
  (∀ x : ℝ, w < x → curve a b x < v) ∧
  (∫ x in (0:ℝ)..w, (curve a b x - v))=0
def answer (a b : ℝ) := a/3*Real.sqrt (2*a/(3*b))
def gold : ℝ := 2761676392789957/100000000000000
theorem area (a b w v : ℝ) :
    (∫ x in (0:ℝ)..w, (curve a b x - v))=a*w^2/2-b*w^4/4-v*w := by
  unfold curve
  rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable; fun_prop) intervalIntegrable_const,
      intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable; fun_prop)
        (by apply Continuous.intervalIntegrable; fun_prop),intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul, integral_pow, integral_id,intervalIntegral.integral_const]
  norm_num
  <;> ring
theorem unique {a b v : ℝ} (hb : 0<b) (h : Spec a b v) : v=answer a b := by
  obtain ⟨_,u,w,h1,h2,_,e,_,_,_,i⟩ := h
  rw [area,← e] at i
  unfold curve at e i
  have hw := h1.trans h2
  have eq : w^2=2*a/(3*b) := by
    rw [eq_div_iff (by positivity)]
    apply mul_left_cancel₀ (show w^2 ≠ 0 by positivity)
    linarith
  unfold answer
  rw [← eq,Real.sqrt_sq hw.le,←e]
  have q := (eq_div_iff (by positivity : (3:ℝ)*b ≠ 0)).mp eq
  linear_combination -w/3*q
theorem solves (a b : ℝ) (ha : 0<a) (hb : 0<b) : Spec a b (answer a b) := by
  let w := Real.sqrt (2*a/(3*b))
  have hw : 0 < w := by unfold w; positivity
  have q : 3*b*w^2 = 2*a := by
    unfold w; rw [Real.sq_sqrt (by positivity)]; field_simp
  let u := w*(Real.sqrt 3-1)/2
  have hu : 0<u := by
    have : 1 < Real.sqrt 3 := by rw [Real.lt_sqrt (by norm_num)]; norm_num
    unfold u; exact div_pos (mul_pos hw (sub_pos.mpr this)) (by norm_num)
  have lt : u<w := by
    have : Real.sqrt 3 < 3 := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
    unfold u; nlinarith
  have eu : u^2+u*w=w^2/2 := by
    unfold u; linear_combination w^2/4 * Real.sq_sqrt (by norm_num : (0:ℝ)≤3)
  have fac (x : ℝ) : curve a b x - a/3*w = b*(w-x)*(x-u)*(x+u+w) := by
    unfold curve
    linear_combination (w/6-x/2)*q+b*(w-x)*eu
  change Spec a b (a/3*w)
  refine ⟨by positivity,u,w,hu,lt,sub_eq_zero.mp (by rw [fac];ring),
    sub_eq_zero.mp (by rw [fac];ring),?_,?_,?_,?_⟩
  · intro x hx
    rw [← sub_neg,fac]
    exact mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (mul_pos hb (sub_pos.mpr (hx.2.trans lt)))
      (sub_neg.mpr hx.2)) (by linarith [hx.1])
  · intro x hx
    rw [← sub_pos,fac]
    exact mul_pos (mul_pos (mul_pos hb (sub_pos.mpr hx.2)) (sub_pos.mpr hx.1)) (by linarith [hx.1])
  · intro x hx
    rw [← sub_neg,fac]
    exact mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hb (sub_neg.mpr hx))
      (sub_pos.mpr (lt.trans hx))) (by linarith)
  · rw [area]; linear_combination -w^2/12*q
theorem refutes : ¬ Spec 63 28 gold := by
  intro h
  have e := unique (by norm_num) h
  have q := congrArg (fun x : ℝ => x^2) e
  change gold^2 = (answer 63 28)^2 at q
  unfold answer at q
  rw [mul_pow,Real.sq_sqrt (by positivity)] at q
  norm_num [gold] at q
theorem negative : ¬ Spec 63 28 0 := by intro h; exact lt_irrefl _ h.1
end
end P16
