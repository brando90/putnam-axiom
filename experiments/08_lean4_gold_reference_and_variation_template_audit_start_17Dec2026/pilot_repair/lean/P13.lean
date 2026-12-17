import Mathlib

namespace P13
noncomputable section
abbrev Point := ℝ × ℝ × ℝ
def surface (A B C x y z : ℝ) := x^2/A^2 + y^2/B^2 + z^2/C^2 = 1

-- A translated linear image of the unit circle whose displacement vectors
-- all have length r. Testing both signs includes antipodes.
def circle (A B C r : ℝ) : Prop := 0 < r ∧ ∃ o u v : Point,
  ∀ s t : ℝ, s^2 + t^2 = 1 →
    let x := s*u.1+t*v.1
    let y := s*u.2.1+t*v.2.1
    let z := s*u.2.2+t*v.2.2
    x^2+y^2+z^2 = r^2 ∧ surface A B C (o.1+x) (o.2.1+y) (o.2.2+z)

def Spec (f : ℝ → ℝ → ℝ → ℝ) :=
  ∀ A B C : ℝ, A > B → B > C → C > 0 → IsGreatest {r | circle A B C r} (f A B C)

-- First snapshot renames axes to n,a,b, so the literal b denotes the shortest axis.
def gold (_ _ C : ℝ) := C
def wrong (A _ _ : ℝ) := A
def corrected (_ B _ : ℝ) := B

theorem witness : circle (20/3) 5 (15/4) 5 := by
  refine ⟨by norm_num, (0,0,0), (4,0,3), (0,5,0), ?_⟩
  intro s t h
  norm_num [surface]
  constructor <;> nlinarith

theorem refutes : ¬ Spec gold := by
  intro h
  have hh := (h (20/3) 5 (15/4) (by norm_num) (by norm_num) (by norm_num)).2
    (show 5 ∈ {r | circle (20/3) 5 (15/4) r} from witness)
  norm_num [gold] at hh

theorem yz (A B C x y z : ℝ) (hbc : B > C) (hc : C > 0) (h : surface A B C x y z) :
    y^2 + z^2 ≤ B^2 := by
  have hb : 0 < B := by linarith
  have hx : 0 ≤ x^2/A^2 := by positivity
  have hz : z^2/B^2 ≤ z^2/C^2 := div_le_div_of_nonneg_left (sq_nonneg _) (by positivity) (by nlinarith)
  unfold surface at h
  apply (div_le_one (by positivity : 0 < B^2)).mp
  rw [add_div]
  linarith

theorem direction (u v : ℝ) : ∃ s t : ℝ, s^2+t^2=1 ∧ s*u+t*v=0 := by
  by_cases h : u^2+v^2 = 0
  · exact ⟨1,0,by norm_num,by nlinarith [sq_nonneg v]⟩
  let k := Real.sqrt (u^2+v^2)
  have hk : k^2 = u^2+v^2 := Real.sq_sqrt (by positivity)
  have hn : k ≠ 0 := fun he => h (by rw [← hk, he]; norm_num)
  refine ⟨v/k,-u/k,?_,?_⟩
  · rw [div_pow, div_pow, neg_sq, ← add_div, add_comm, ← hk, div_self (pow_ne_zero 2 hn)]
  · field_simp; ring

theorem upper (A B C r : ℝ) (hbc : B > C) (hc : C > 0) (h : circle A B C r) : r ≤ B := by
  obtain ⟨_, o, u, v, hall⟩ := h
  obtain ⟨s,t,hst,hx⟩ := direction u.1 v.1
  have hp := hall s t hst
  have hm := hall (-s) (-t) (by simpa using hst)
  dsimp only at hp hm
  have h1 := yz _ _ _ _ _ _ hbc hc hp.2
  have h2 := yz _ _ _ _ _ _ hbc hc hm.2
  have he := hp.1
  rw [hx] at he
  nlinarith [sq_nonneg o.2.1, sq_nonneg o.2.2]

theorem negative : ¬ Spec wrong := by
  intro h
  have hg := (h 3 2 1 (by norm_num) (by norm_num) (by norm_num)).1
  have hh := upper 3 2 1 3 (by norm_num) (by norm_num) hg
  norm_num at hh

theorem template : Spec corrected := by
  intro A B C hab hbc hc
  have hb : 0 < B := by linarith
  have ha : 0 < A := by linarith
  have hab2 : 0 < A^2-B^2 := by nlinarith
  have hbc2 : 0 < B^2-C^2 := by nlinarith
  have hac2 : 0 < A^2-C^2 := by linarith
  let X := Real.sqrt (A^2*(B^2-C^2)/(A^2-C^2))
  let Z := Real.sqrt (C^2*(A^2-B^2)/(A^2-C^2))
  have hx : X^2 = A^2*(B^2-C^2)/(A^2-C^2) := Real.sq_sqrt (by positivity)
  have hz : Z^2 = C^2*(A^2-B^2)/(A^2-C^2) := Real.sq_sqrt (by positivity)
  have he : X^2 + Z^2 = B^2 := by rw [hx, hz]; field_simp; ring
  have he' : X^2/A^2 + Z^2/C^2 = 1 := by rw [hx,hz]; field_simp; ring
  refine ⟨⟨hb, (0,0,0), (X,0,Z), (0,B,0), ?_⟩, fun r h => upper A B C r hbc hc h⟩
  intro s t h
  simp only [corrected, surface, zero_add, add_zero, mul_zero, mul_pow]
  constructor
  · linear_combination s^2 * he + B^2 * h
  · rw [mul_div_assoc, mul_div_assoc, mul_div_assoc, div_self (by positivity : B^2 ≠ 0)]
    linear_combination s^2 * he' + h

end
end P13
