import Mathlib

open Real intervalIntegral

namespace PA

-- @@core

/-- Area of the horizontal cross-section at height `z`: a cubic in `z`. -/
def area (a0 a1 a2 a3 : ℝ) (z : ℝ) : ℝ := a0 * z ^ 3 + a1 * z ^ 2 + a2 * z + a3

/-- Stored key: V = (1/6) h (B₁ + B₂ + 4M), as a function of h, B₁, B₂, M
(adding the requested a₀ = 0 leaves it unchanged). -/
noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ → ℝ :=
  fun h B1 B2 M => (1 / 6 : ℝ) * h * (B1 + B2 + 4 * M)

/-- For every height h > 0 and every cubic area law, the volume
∫_{-h/2}^{h/2} Area(z) dz equals the key evaluated at
B₁ = Area(h/2), B₂ = Area(-h/2), M = Area(0). -/
theorem statement :
    ∀ h a0 a1 a2 a3 : ℝ, 0 < h →
      (∫ z in (-h / 2)..(h / 2), area a0 a1 a2 a3 z) =
        answer h (area a0 a1 a2 a3 (h / 2)) (area a0 a1 a2 a3 (-h / 2))
          (area a0 a1 a2 a3 0) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ h a0 a1 a2 a3 : ℝ, 0 < h :=
  ⟨1, 0, 0, 0, 0, one_pos⟩

end PA
