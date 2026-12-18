import Mathlib

open MeasureTheory

namespace PA

-- @@core
abbrev Point := Fin 3 → ℝ

noncomputable def squaredDistance (p q : Point) : ℝ :=
  ∑ i : Fin 3, (p i - q i) ^ 2

def cube : Set Point :=
  {p | ∀ i, 0 ≤ p i ∧ p i ≤ 4}

def vertices : Set Point :=
  {w | ∀ i, w i = 0 ∨ w i = 4}

def vertex : Point := fun _ => 0

def center : Point := fun _ => 2

noncomputable def region : Set Point :=
  {p | p ∈ cube ∧
    4 ≤ squaredDistance p center ∧
    ∀ w ∈ vertices, w ≠ vertex →
      squaredDistance p vertex < squaredDistance p w}

noncomputable abbrev answer : ℝ := 8 - 4 * Real.pi / 3

theorem statement : volume region = ENNReal.ofReal answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
