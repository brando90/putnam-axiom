import Mathlib

namespace PA

-- @@core
-- NOTES: Standard geometric reading of the can buoy: a right circular cylinder of radius r > 0
-- and altitude h > 0 capped at both ends by outward-pointing right circular cones of base
-- radius r and altitude h, with exterior surface area (excluding interior circular interfaces)
-- and h₀ denoting the common cylinder/cone altitude at maximum volume.

noncomputable abbrev answer : ℝ :=
  (2 / 5 : ℝ) * Real.sqrt 5

noncomputable def cylinderLateralArea (r h : ℝ) : ℝ :=
  2 * Real.pi * r * h

noncomputable def coneLateralArea (r h : ℝ) : ℝ :=
  Real.pi * r * Real.sqrt (r ^ 2 + h ^ 2)

noncomputable def cylinderVolume (r h : ℝ) : ℝ :=
  Real.pi * r ^ 2 * h

noncomputable def coneVolume (r h : ℝ) : ℝ :=
  Real.pi * r ^ 2 * h / 3

noncomputable def buoySurfaceArea (r hCyl hCone : ℝ) : ℝ :=
  cylinderLateralArea r hCyl + 2 * coneLateralArea r hCone

noncomputable def buoyVolume (r hCyl hCone : ℝ) : ℝ :=
  cylinderVolume r hCyl + 2 * coneVolume r hCone

def IsFeasibleBuoy (S r h : ℝ) : Prop :=
  0 < r ∧ 0 < h ∧ buoySurfaceArea r h h = S

def IsMaxVolumeBuoy (S r₀ h₀ : ℝ) : Prop :=
  IsFeasibleBuoy S r₀ h₀ ∧
  ∀ r h : ℝ, IsFeasibleBuoy S r h → buoyVolume r h h ≤ buoyVolume r₀ h₀ h₀

theorem statement (S : ℝ) (hS : 0 < S) :
    {q : ℝ | ∃ r₀ h₀ : ℝ, IsMaxVolumeBuoy S r₀ h₀ ∧ q = h₀ / r₀} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ S : ℝ, 0 < S :=
  ⟨1, by norm_num⟩

end PA
