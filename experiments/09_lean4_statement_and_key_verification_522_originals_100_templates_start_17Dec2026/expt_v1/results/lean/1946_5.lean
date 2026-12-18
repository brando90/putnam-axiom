import Mathlib

open Set MeasureTheory

namespace PA

-- @@core

abbrev Pt3 : Type := ℝ × ℝ × ℝ

noncomputable def ellipsoidLHS (a b c : ℝ) (p : Pt3) : ℝ :=
  p.1 ^ 2 / a ^ 2 + p.2.1 ^ 2 / b ^ 2 + p.2.2 ^ 2 / c ^ 2

def ellipsoid (a b c : ℝ) : Set Pt3 :=
  {p | ellipsoidLHS a b c p = 1}

def coordPlanes : Set Pt3 :=
  {p | p.1 = 0 ∨ p.2.1 = 0 ∨ p.2.2 = 0}

def isTangentPlane (a b c : ℝ) (P : Set Pt3) : Prop :=
  ∃ p ∈ ellipsoid a b c, P = {q | fderiv ℝ (ellipsoidLHS a b c) p (q - p) = 0}

def isRegionBoundedByCoordAndPlane (R P : Set Pt3) : Prop :=
  IsOpen R ∧ IsConnected R ∧ Bornology.IsBounded R ∧
    Disjoint R (coordPlanes ∪ P) ∧ frontier R ⊆ coordPlanes ∪ P

noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ :=
  fun a b c => (1 : ℝ) / 2 * Real.sqrt 3 * a * b * c

theorem statement (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    IsLeast
      {v : ℝ | ∃ (P : Set Pt3) (R : Set Pt3),
        isTangentPlane a b c P ∧
        isRegionBoundedByCoordAndPlane R P ∧
        v = ENNReal.toReal (volume R)}
      (answer a b c) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ a b c : ℝ, 0 < a ∧ 0 < b ∧ 0 < c :=
  ⟨1, 1, 1, by norm_num, by norm_num, by norm_num⟩

end PA
