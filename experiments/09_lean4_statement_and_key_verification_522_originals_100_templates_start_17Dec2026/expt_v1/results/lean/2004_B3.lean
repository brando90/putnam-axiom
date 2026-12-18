import Mathlib

open Set MeasureTheory

namespace PA

-- @@core
abbrev Plane := EuclideanSpace ℝ (Fin 2)

def region (a : ℕ) (f : ℝ → ℝ) : Set Plane :=
  {p | 0 ≤ p 0 ∧ p 0 ≤ (a : ℝ) ∧ 0 ≤ p 1 ∧ p 1 ≤ f (p 0)}

-- Euclidean boundary length, possibly infinite.
noncomputable def perimeter (a : ℕ) (f : ℝ → ℝ) : ENNReal :=
  MeasureTheory.Measure.hausdorffMeasure 1 (frontier (region a f))

def admissible (a : ℕ) : Prop :=
  0 < a ∧ ∃ f : ℝ → ℝ,
    ContinuousOn f (Icc 0 (a : ℝ)) ∧
    (∀ x ∈ Icc 0 (a : ℝ), 0 ≤ f x) ∧
    ∃ k : ℝ, (∫ x in (0 : ℝ)..(a : ℝ), f x) = k ∧
      perimeter a f = ENNReal.ofReal k

noncomputable abbrev answer : ℕ := 3

theorem statement : IsLeast {a : ℕ | admissible a} answer := by
  sorry

-- @@nonvac
-- The statement has no external hypotheses.
example : True := trivial

end PA
