import Mathlib

open MeasureTheory

namespace PA

-- @@core

/-- Signed sine of the cone's half-angle (negative when R < r, i.e. apex on the other side). -/
noncomputable def sinA (r R : ℝ) : ℝ := (R - r) / (R + r)

/-- Signed tangent of the cone's half-angle. -/
noncomputable def tanA (r R : ℝ) : ℝ := (R - r) / (2 * Real.sqrt (R * r))

/-- x-coordinate of the cone's apex (on the side of the smaller sphere; valid for r ≠ R). -/
noncomputable def apex (r R : ℝ) : ℝ := 2 * R * r / (R - r)

/-- The ring-shaped region. The sphere of radius R is centered at (-R,0,0) and the sphere of
radius r at (r,0,0), so they touch at the origin. The region is inside the common tangent cone
(axis = x-axis, apex `apex r R`), outside both balls, and between the planes of the two circles
of tangency, x = -2Rr/(R+r) and x = 2Rr/(R+r). The apex satisfies |apex| > 2Rr/(R+r), so inside
this slab only the nappe that touches the spheres counts. The definition is symmetric in which
radius is larger. -/
def ring (r R : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {p | p.2.1 ^ 2 + p.2.2 ^ 2 ≤ ((apex r R - p.1) * tanA r R) ^ 2 ∧
       R ^ 2 ≤ (p.1 + R) ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 ∧
       r ^ 2 ≤ (p.1 - r) ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 ∧
       -R + R * sinA r R ≤ p.1 ∧ p.1 ≤ r + r * sinA r R}

noncomputable abbrev answer (r R : ℝ) : ℝ := (4 * Real.pi / 3) * (R ^ 2 * r ^ 2 / (R + r))

theorem statement (r R : ℝ) (hr : 0 < r) (hR : 0 < R) (hne : r ≠ R) :
    (volume (ring r R)).toReal = answer r R := by sorry

-- @@nonvac

theorem nonvacuity : ∃ r R : ℝ, 0 < r ∧ 0 < R ∧ r ≠ R :=
  ⟨1, 2, by norm_num, by norm_num, by norm_num⟩

end PA
