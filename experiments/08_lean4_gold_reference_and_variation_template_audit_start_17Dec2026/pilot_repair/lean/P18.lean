import Mathlib
namespace P18
noncomputable section
-- In affine coordinates A=(0,0), B=(1,0), C=(0,1), the three side points
-- are E=(e,1-e), F=(0,f), G=(1-g,0). Area ratios are affine invariant.
def R (f : ℝ) : ℝ × ℝ := (1/2,f/2)
def S (g : ℝ) : ℝ × ℝ := ((1-g)/2,1/2)
def T (e : ℝ) : ℝ × ℝ := (e/2,(1-e)/2)
def det (x y z : ℝ × ℝ) :=
  (y.1-x.1)*(z.2-x.2)-(y.2-x.2)*(z.1-x.1)
def Cevian (e f g : ℝ) := e ∈ Set.Icc (0:ℝ) 1 ∧ f ∈ Set.Icc (0:ℝ) 1 ∧ g ∈ Set.Icc (0:ℝ) 1 ∧
  det (0,0) (e,1-e) (R f) = 0 ∧ det (1,0) (0,f) (S g) = 0 ∧ det (0,1) (1-g,0) (T e) = 0
def Spec (K ans : ℝ) := (∃ e f g, Cevian e f g) ∧
  ∀ e f g, Cevian e f g → K * |det (R f) (S g) (T e)| = ans
def z := (Real.sqrt 5-1)/2
def answer (K : ℝ) := K*(7-3*Real.sqrt 5)/4
def gold (K : ℝ) := (7-3*K*Real.sqrt 5)/4
theorem golden : z^2+z=1 ∧ 0<z ∧ z<2/3 := by
  have h := Real.sq_sqrt (by norm_num : (0:ℝ)≤5)
  unfold z
  refine ⟨by nlinarith,?_,?_⟩ <;> nlinarith [Real.sqrt_nonneg 5]
theorem witness : Cevian z z z := by
  obtain ⟨a,b,c⟩ := golden
  norm_num [Cevian,det,R,S,T]
  <;> grind
theorem fixed (x y z' : ℝ) (h : 0≤x) (a : x*(1+y)=1) (b : y*(1+z')=1)
    (c : z'*(1+x)=1) : x=z := by
  have p : x^2+x=1 := by
    have q : (x^2+x-1)*2=0 := by
      linear_combination (2+x)*a - x*(1+x)*b + x*y*c
    linarith
  have hz := golden
  have eq : (x-z)*(x+z+1)=0 := by nlinarith [hz.1]
  exact sub_eq_zero.mp ((mul_eq_zero.mp eq).resolve_right (by linarith [hz.2.1]))
theorem solves (K : ℝ) : Spec K (answer K) := by
  refine ⟨⟨z,z,z,witness⟩,?_⟩
  rintro e f g ⟨he,hf,hg,a,b,c⟩
  simp only [det,R,S,T] at a b c
  have p : e*(1+f)=1 := by linarith
  have q : f*(1+g)=1 := by linarith
  have t : g*(1+e)=1 := by linarith
  rw [fixed _ _ _ he.1 p q t,fixed _ _ _ hf.1 q t p,fixed _ _ _ hg.1 t p q]
  have d : det (R z) (S z) (T z) = 1-3*z/2 := by
    simp only [det,R,S,T]; nlinarith [golden.1]
  rw [d,abs_of_pos (by linarith [golden.2.2] : 0<1-3*z/2)]
  unfold answer z
  ring
theorem refutes (K : ℝ) (h : 1<K) : ¬ Spec K (gold K) := by
  intro H
  have e := (H.2 _ _ _ witness).symm.trans ((solves K).2 _ _ _ witness)
  unfold gold answer at e
  linarith
theorem negative : ¬ Spec 15 (-1) := by
  intro h
  have e := h.2 _ _ _ witness
  linarith [abs_nonneg (det (R z) (S z) (T z))]
end
end P18
