import Mathlib

open Set MeasureTheory

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 4 / Real.pi ^ 2

def diskInterior : Set (ℝ × ℝ) :=
  {q | q.1 ^ 2 + q.2 ^ 2 < 1}

def closedDisk : Set (ℝ × ℝ) :=
  {q | q.1 ^ 2 + q.2 ^ 2 ≤ 1}

noncomputable def circlePoint (θ : ℝ) : ℝ × ℝ :=
  (Real.cos θ, Real.sin θ)

def rectangle (p q : ℝ × ℝ) : Set (ℝ × ℝ) :=
  Set.Icc (min p.1 q.1) (max p.1 q.1) ×ˢ
    Set.Icc (min p.2 q.2) (max p.2 q.2)

noncomputable def sampleSpace : Set (ℝ × (ℝ × ℝ)) :=
  Set.Ico 0 (2 * Real.pi) ×ˢ diskInterior

noncomputable def favorable : Set (ℝ × (ℝ × ℝ)) :=
  {s | s ∈ sampleSpace ∧ rectangle (circlePoint s.1) s.2 ⊆ closedDisk}

-- Normalized product Lebesgue volume models independent uniform sampling.
theorem statement :
    (volume favorable).toReal / (volume sampleSpace).toReal = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
