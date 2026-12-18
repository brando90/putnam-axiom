import Mathlib

namespace PA

-- @@core
abbrev Point := Fin 3 → ℝ

def dot (P Q : Point) : ℝ := ∑ i, P i * Q i

def OnSphere (P : Point) : Prop := dot P P = 1

noncomputable def sphericalDistance (P Q : Point) : ℝ :=
  Real.arccos (dot P Q)

def ellipse (A B : Point) (c : ℝ) : Set Point :=
  {P | OnSphere P ∧ sphericalDistance P A + sphericalDistance P B = c}

-- A circle is a nondegenerate plane section of the unit sphere.
def IsCircle (S : Set Point) : Prop :=
  ∃ n : Point, ∃ h : ℝ,
    OnSphere n ∧ -1 < h ∧ h < 1 ∧
    S = {P | OnSphere P ∧ dot n P = h}

noncomputable abbrev answer : ℝ := Real.pi

theorem statement (A B : Point)
    (hA : OnSphere A) (hB : OnSphere B)
    (hne : A ≠ B) (hanti : A ≠ -B) :
    ∀ c : ℝ, IsCircle (ellipse A B c) ↔ c = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ A B : Point,
    OnSphere A ∧ OnSphere B ∧ A ≠ B ∧ A ≠ -B := by
  refine ⟨![1, 0, 0], ![0, 1, 0], ?_, ?_, ?_, ?_⟩
  · norm_num [OnSphere, dot, Fin.sum_univ_succ]
  · norm_num [OnSphere, dot, Fin.sum_univ_succ]
  · intro h
    have h0 := congrFun h 0
    norm_num at h0
  · intro h
    have h0 := congrFun h 0
    norm_num at h0

end PA
