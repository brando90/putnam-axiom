import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 + (3 / 4 : ℝ) * Real.sqrt 3

-- The circle is centered at the origin, with A at angle 0.
-- B, C, D, E occur counterclockwise at angles b, c, d, e.
def Admissible (b c d e : ℝ) : Prop :=
  0 < b ∧ b < c ∧ c < d ∧ d < e ∧ e < 2 * Real.pi ∧
    (Real.cos c - 1) * (Real.cos d - Real.cos b) +
      Real.sin c * (Real.sin d - Real.sin b) = 0

noncomputable def vertex (t : ℝ) : ℝ × ℝ :=
  (Real.cos t, Real.sin t)

def det (p q : ℝ × ℝ) : ℝ := p.1 * q.2 - p.2 * q.1

-- Shoelace area for the counterclockwise vertices.
noncomputable def area (b c d e : ℝ) : ℝ :=
  (det (vertex 0) (vertex b) + det (vertex b) (vertex c) +
    det (vertex c) (vertex d) + det (vertex d) (vertex e) +
    det (vertex e) (vertex 0)) / 2

theorem statement :
    IsGreatest {s : ℝ | ∃ b c d e : ℝ,
      Admissible b c d e ∧ s = area b c d e} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ b c d e : ℝ, Admissible b c d e := by
  refine ⟨Real.pi / 2, Real.pi, Real.pi + Real.pi / 2,
    Real.pi + 3 * Real.pi / 4, ?_⟩
  unfold Admissible
  refine ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos],
    by linarith [Real.pi_pos], by linarith [Real.pi_pos],
    by linarith [Real.pi_pos], ?_⟩
  simp [Real.cos_add]

end PA
