import Mathlib

namespace PA

-- @@core
abbrev Point := ℝ × ℝ × ℝ

noncomputable def squaredDistance (p q : Point) : ℝ :=
  (p.1 - q.1) ^ 2 + (p.2.1 - q.2.1) ^ 2 + (p.2.2 - q.2.2) ^ 2

noncomputable def linePlus (θ t : ℝ) : Point :=
  (t * Real.cos θ, t * Real.sin θ, 0)

noncomputable def lineMinus (θ t : ℝ) : Point :=
  (t * Real.cos θ, -(t * Real.sin θ), 0)

-- Tangency means that the line meets the sphere in exactly one point.
def IsCenter (r θ : ℝ) (p : Point) : Prop :=
  (∃! t : ℝ, squaredDistance p (linePlus θ t) = r ^ 2) ∧
  (∃! t : ℝ, squaredDistance p (lineMinus θ t) = r ^ 2)

-- Both signs in the reference key must hold simultaneously.
noncomputable abbrev answer (r θ : ℝ) : Set Point :=
  {p | p.2.2 ^ 2 + (p.1 * Real.sin θ - p.2.1 * Real.cos θ) ^ 2 = r ^ 2 ∧
       p.2.2 ^ 2 + (p.1 * Real.sin θ + p.2.1 * Real.cos θ) ^ 2 = r ^ 2}

theorem statement (r θ : ℝ) (hr : 0 < r)
    (hθ : 0 < θ) (hθ' : θ < Real.pi / 2) :
    {p : Point | IsCenter r θ p} = answer r θ := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ r θ : ℝ, 0 < r ∧ 0 < θ ∧ θ < Real.pi / 2 := by
  refine ⟨1, Real.pi / 4, by norm_num, ?_, ?_⟩ <;> linarith [Real.pi_pos]

end PA
