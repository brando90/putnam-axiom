import Mathlib

namespace PA

-- @@core
def IsStraightLine (L : Set (ℝ × ℝ × ℝ)) : Prop :=
  ∃ p v : ℝ × ℝ × ℝ, v ≠ 0 ∧ L = {q | ∃ t : ℝ, q = p + t • v}

def givenLine1 : Set (ℝ × ℝ × ℝ) :=
  {p | p.1 = 1 ∧ p.2.1 = 0}

def givenLine2 : Set (ℝ × ℝ × ℝ) :=
  {p | p.2.2 = 1 ∧ p.1 = 0}

def givenLine3 : Set (ℝ × ℝ × ℝ) :=
  {p | p.2.1 = 1 ∧ p.2.2 = 0}

def givenLine4 : Set (ℝ × ℝ × ℝ) :=
  {p | p.1 = p.2.1 ∧ p.2.1 = -6 * p.2.2}

def CutsAllFour (L : Set (ℝ × ℝ × ℝ)) : Prop :=
  IsStraightLine L ∧
    (L ∩ givenLine1).Nonempty ∧
    (L ∩ givenLine2).Nonempty ∧
    (L ∩ givenLine3).Nonempty ∧
    (L ∩ givenLine4).Nonempty

def HasYAsFuncOfZ (L : Set (ℝ × ℝ × ℝ)) (f : ℝ → ℝ) : Prop :=
  ∀ y z : ℝ, (∃ x : ℝ, (x, y, z) ∈ L) ↔ y = f z

noncomputable abbrev answer : ℝ → ℝ := fun z => 2 - z

theorem statement :
    ∃ (L₁ L₂ : Set (ℝ × ℝ × ℝ)) (f₁ f₂ : ℝ → ℝ),
      L₁ ≠ L₂ ∧
      (∀ L, CutsAllFour L ↔ L = L₁ ∨ L = L₂) ∧
      HasYAsFuncOfZ L₁ f₁ ∧
      HasYAsFuncOfZ L₂ f₂ ∧
      (∀ z : ℝ, f₁ z + f₂ z = answer z) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
