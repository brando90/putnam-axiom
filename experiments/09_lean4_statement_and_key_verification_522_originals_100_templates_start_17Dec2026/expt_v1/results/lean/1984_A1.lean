import Mathlib

open MeasureTheory

namespace PA

-- @@core
abbrev Space := EuclideanSpace ℝ (Fin 3)

def brick (a b c : ℝ) : Set Space :=
  {x | 0 ≤ x 0 ∧ x 0 ≤ a ∧
       0 ≤ x 1 ∧ x 1 ≤ b ∧
       0 ≤ x 2 ∧ x 2 ≤ c}

def expandedBrick (a b c : ℝ) : Set Space :=
  {x | ∃ y ∈ brick a b c, dist x y ≤ 1}

noncomputable abbrev answer (a b c : ℝ) : ℝ :=
  a * b * c + 2 * (a * b + a * c + b * c) +
    Real.pi * (a + b + c) + 4 * Real.pi / 3

theorem statement (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    volume (expandedBrick a b c) ≠ ⊤ ∧
    (volume (expandedBrick a b c)).toReal = answer a b c := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c : ℝ, 0 < a ∧ 0 < b ∧ 0 < c := by
  exact ⟨1, 1, 1, by norm_num, by norm_num, by norm_num⟩

end PA
