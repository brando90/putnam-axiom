import Mathlib
namespace P05
-- Identify z with (x,y), and the coefficients with (a,b) and (c,d).
def Hyp (R a b c d : ℝ) := ∀ x y : ℝ, x^2+y^2=R^2 →
  (R*(x^2-y^2)+a*x-b*y+c)^2 + (2*R*x*y+a*y+b*x+d)^2 = R^2
def Spec (R : ℝ) (v : ℝ × ℝ) :=
  ∃ a b c d, Hyp R a b c d ∧ v=(a+c,b+d) ∧
    ∀ A B C D, Hyp R A B C D → (A,B,C,D)=(a,b,c,d)
def gold : ℝ × ℝ := (0,0)
theorem axial {R a b c d : ℝ} (h : Hyp R a b c d) :
    R^6+R^2*(a^2+b^2)+c^2+d^2 = R^2 := by
  linear_combination (h R 0 (by ring) + h (-R) 0 (by ring) +
    h 0 R (by ring) + h 0 (-R) (by ring))/4
theorem impossible (R : ℝ) (hr : 1 < R) (v : ℝ × ℝ) : ¬ Spec R v := by
  rintro ⟨a,b,c,d,h,_⟩
  have hp : R^2 < R^6 := pow_lt_pow_right₀ hr (by decide)
  linarith [axial h,show 0 ≤ R^2*(a^2+b^2) by positivity,sq_nonneg c,sq_nonneg d]
theorem witness : Hyp 1 0 0 0 0 := by
  intro x y h
  linear_combination (x^2+y^2+1)*h
theorem solves : Spec 1 gold := by
  refine ⟨0,0,0,0,witness,by simp [gold],?_⟩
  intro A B C D h
  have e := axial h
  norm_num at e
  have a : A=0 := by nlinarith [sq_nonneg B,sq_nonneg C,sq_nonneg D]
  have b : B=0 := by nlinarith [sq_nonneg A,sq_nonneg C,sq_nonneg D]
  have c : C=0 := by nlinarith [sq_nonneg A,sq_nonneg B,sq_nonneg D]
  have d : D=0 := by nlinarith [sq_nonneg A,sq_nonneg B,sq_nonneg C]
  rw [a,b,c,d]
theorem negative : ¬ Spec 1 (1,0) := by
  obtain ⟨a,b,c,d,_,he,hu⟩ := solves
  rintro ⟨A,B,C,D,h,hv,_⟩
  have e := hu A B C D h
  simp at e
  obtain ⟨rfl,rfl,rfl,rfl⟩ := e
  rw [← he] at hv
  norm_num [gold] at hv
end P05
