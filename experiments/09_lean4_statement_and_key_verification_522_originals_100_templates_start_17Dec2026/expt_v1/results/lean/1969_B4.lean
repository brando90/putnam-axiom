import Mathlib

open scoped BigOperators

namespace PA

-- @@core

abbrev Plane := EuclideanSpace ℝ (Fin 2)

def polygonalLengths (c : ℝ → Plane) : Set ℝ :=
  {s | ∃ (n : ℕ) (t : ℕ → ℝ),
    Monotone t ∧ t 0 = 0 ∧ t n = 1 ∧
    s = ∑ i ∈ Finset.range n, dist (c (t i)) (c (t (i + 1)))}

def UnitCurve (c : ℝ → Plane) : Prop :=
  ContinuousOn c (Set.Icc 0 1) ∧
  IsLUB (polygonalLengths c) 1

def Encloses
    (c : ℝ → Plane) (p : Plane)
    (R : Plane ≃ₗᵢ[ℝ] Plane) (a b : ℝ) : Prop :=
  ∀ t ∈ Set.Icc (0 : ℝ) 1,
    0 ≤ (R (c t - p)) 0 ∧ (R (c t - p)) 0 ≤ a ∧
    0 ≤ (R (c t - p)) 1 ∧ (R (c t - p)) 1 ≤ b

def sufficientAreas : Set ℝ :=
  {A | ∀ c : ℝ → Plane, UnitCurve c →
    ∃ (p : Plane) (R : Plane ≃ₗᵢ[ℝ] Plane) (a b : ℝ),
      0 < a ∧ 0 < b ∧ Encloses c p R a b ∧ a * b ≤ A}

noncomputable abbrev answer : ℝ := 1 / 4

-- Keep the source's maximum request; this assertion is false.
theorem statement : IsGreatest sufficientAreas answer := by
  sorry

-- @@nonvac

-- The extremal assertion has no external hypotheses.
example : True := trivial

-- Independently certify the source defect without using statement.
theorem no_maximum : ¬ ∃ A : ℝ, IsGreatest sufficientAreas A := by
  rintro ⟨A, hA⟩
  have hnext : A + 1 ∈ sufficientAreas := by
    intro c hc
    obtain ⟨p, R, a, b, ha, hb, hencloses, harea⟩ := hA.1 c hc
    exact ⟨p, R, a, b, ha, hb, hencloses, by linarith⟩
  have hle : A + 1 ≤ A := hA.2 hnext
  linarith

end PA
