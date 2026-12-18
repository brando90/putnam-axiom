import Mathlib

open MeasureTheory Set

namespace PA

-- @@core
abbrev Point := ℝ × ℝ

def disk (c : Point) (r : ℝ) : Set Point :=
  {p | (p.1 - c.1) ^ 2 + (p.2 - c.2) ^ 2 < r ^ 2}

noncomputable def uniformDisk (c : Point) (r : ℝ) : Measure Point :=
  (volume (disk c r))⁻¹ • volume.restrict (disk c r)

noncomputable def fourPoints (c : Point) (r : ℝ) :
    Measure (Fin 4 → Point) :=
  Measure.pi (fun _ : Fin 4 => uniformDisk c r)

def convexQuadrilateral (p : Fin 4 → Point) : Prop :=
  ∀ i : Fin 4, p i ∉ convexHull ℝ (p '' {j | j ≠ i})

noncomputable abbrev answer : ℝ := 1 - 35 / (12 * Real.pi ^ 2)

theorem statement (c : Point) (r : ℝ) (hr : 0 < r) :
    ((fourPoints c r) {p | convexQuadrilateral p}).toReal = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ c : Point, ∃ r : ℝ, 0 < r := by
  exact ⟨(0, 0), 1, by norm_num⟩

end PA
