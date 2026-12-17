import Mathlib

namespace P11
noncomputable section
abbrev Point := ℝ × ℝ

def sq (p q : Point) := (p.1-q.1)^2 + (p.2-q.2)^2
def cross (p q o : Point) := (q.1-p.1)*(o.2-p.2) - (q.2-p.2)*(o.1-p.1)

-- Positive signed distances to the three supporting lines give a center
-- strictly inside a counterclockwise triangle and tangent to all three sides.
def inscribed (p q t o : Point) (a b c r : ℝ) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < r ∧ 0 < cross p q t ∧
  sq p q = a^2 ∧ sq q t = b^2 ∧ sq t p = c^2 ∧
  cross p q o = r*a ∧ cross q t o = r*b ∧ cross t p o = r*c

def value (a b c : ℝ) :=
  let n := (a+b+c)/2
  1/(n-a)^2 + 1/(n-b)^2 + 1/(n-c)^2

def Spec (f : ℝ → ℝ) : Prop :=
  ∀ p q t o a b c r, inscribed p q t o a b c r → value a b c ≤ f r

def gold (r : ℝ) := 1/r^2
def wrong (r : ℝ) := 1/(2*r^2)

theorem witness : inscribed (0,0) (3,0) (0,4) (1,1) 3 5 4 1 := by
  norm_num [inscribed, cross, sq]

theorem refutes : ¬ Spec gold := by
  intro h
  have he := h _ _ _ _ _ _ _ _ witness
  norm_num [value, gold] at he

theorem negative : ¬ Spec wrong := by
  intro h
  have he := h _ _ _ _ _ _ _ _ witness
  norm_num [value, wrong] at he

-- A fixed inradius leaves the expression unbounded even on isosceles triangles.
def height (x : ℝ) := 2*x^2/(x^2-1)
def leg (x : ℝ) := x + 2*x/(x^2-1)

theorem family (x : ℝ) (hx : 4 < x) :
    inscribed (-x,0) (x,0) (0,height x) (0,1) (2*x) (leg x) (leg x) 1 := by
  have hp : 0 < x := by linarith
  have hd : 0 < x^2-1 := by nlinarith
  have hh : 0 < height x := by unfold height; positivity
  have hl : 0 < leg x := by unfold leg; positivity
  have he : x^2 + (height x)^2 = (leg x)^2 := by
    unfold height leg
    field_simp
    ring
  have ht : x * height x - x = leg x := by
    unfold height leg
    field_simp
    ring
  refine ⟨by positivity, hl, hl, by norm_num, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp only [cross]; nlinarith
  · simp only [sq]; ring
  · simp only [sq]; nlinarith only [he]
  · simp only [sq]; nlinarith only [he]
  · simp only [cross]; ring
  · simp only [cross]; nlinarith only [ht]
  · simp only [cross]; nlinarith only [ht]

theorem growth (x : ℝ) (hx : 4 < x) : x/4 < value (2*x) (leg x) (leg x) := by
  have hp : 0 < x := by linarith
  have hd : 0 < x^2-1 := by nlinarith
  let v := (x^2-1)/(2*x)
  have h1 : x/4 < v := by
    unfold v
    apply (lt_div_iff₀ (by positivity : 0 < 2*x)).mpr
    nlinarith
  have h3 : x/4 < v^2 := by
    have hg : 1 < v := by linarith
    nlinarith
  have he : (2*x + leg x + leg x)/2 - 2*x = 2*x/(x^2-1) := by unfold leg; ring
  have hi : 1/(2*x/(x^2-1))^2 = v^2 := by
    unfold v
    field_simp
  have hu : 0 ≤ 1/((2*x+leg x+leg x)/2 - leg x)^2 := by positivity
  unfold value
  dsimp only
  rw [he, hi]
  linarith only [hu, h3]

theorem unbounded (f : ℝ → ℝ) : ¬ Spec f := by
  intro h
  let x := 4*(|f 1|+2)
  have hx : 4 < x := by unfold x; linarith [abs_nonneg (f 1)]
  have hl := h _ _ _ _ _ _ _ _ (family x hx)
  have hg := growth x hx
  have hu : f 1 < x/4 := by unfold x; linarith [le_abs_self (f 1)]
  exact (not_lt_of_ge hl) (hu.trans hg)

end
end P11
