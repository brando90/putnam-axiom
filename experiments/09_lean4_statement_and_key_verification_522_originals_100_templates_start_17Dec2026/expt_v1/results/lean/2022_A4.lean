import Mathlib

open MeasureTheory
open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 2 * Real.exp (1 / 2) - 3

noncomputable def uniformUnit : Measure ℝ :=
  volume.restrict (Set.Icc (0 : ℝ) 1)

instance : IsProbabilityMeasure uniformUnit := by
  constructor
  simp [uniformUnit, Real.volume_Icc]

noncomputable def sequenceLaw : Measure (ℕ → ℝ) :=
  Measure.infinitePi (fun _ : ℕ => uniformUnit)

-- Coordinate x n denotes X_{n+1}; the first ascent at n gives k = n+1.
noncomputable def S (x : ℕ → ℝ) : ℝ := by
  classical
  exact if h : ∃ n : ℕ, x n < x (n + 1) then
    ∑ i ∈ Finset.range (Nat.find h + 1), x i / (2 : ℝ) ^ (i + 1)
  else
    ∑' i : ℕ, x i / (2 : ℝ) ^ (i + 1)

theorem statement :
    Integrable S sequenceLaw ∧ (∫ x, S x ∂sequenceLaw) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
