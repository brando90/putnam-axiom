import Mathlib

open MeasureTheory

namespace PA

-- @@core
noncomputable def firstQuadrantEllipse (a b : ℝ) : Set (ℝ × ℝ) :=
  {p : ℝ × ℝ | 0 ≤ p.1 ∧ 0 ≤ p.2 ∧ p.1 ^ 2 / a ^ 2 + p.2 ^ 2 / b ^ 2 ≤ 1}

noncomputable def revolveXAxis (R : Set (ℝ × ℝ)) : Set (ℝ × ℝ × ℝ) :=
  {q : ℝ × ℝ × ℝ | ∃ r : ℝ, (q.1, r) ∈ R ∧ q.2.1 ^ 2 + q.2.2 ^ 2 = r ^ 2}

noncomputable def semiEllipsoid (a b : ℝ) : Set (ℝ × ℝ × ℝ) :=
  revolveXAxis (firstQuadrantEllipse a b)

noncomputable def vertex (a : ℝ) : ℝ × ℝ × ℝ :=
  (a, 0, 0)

noncomputable def centroid (S : Set (ℝ × ℝ × ℝ)) : ℝ × ℝ × ℝ :=
  ((∫ q in S, q.1) / (volume S).toReal,
   (∫ q in S, q.2.1) / (volume S).toReal,
   (∫ q in S, q.2.2) / (volume S).toReal)

noncomputable def dot3 (p q : ℝ × ℝ × ℝ) : ℝ :=
  p.1 * q.1 + p.2.1 * q.2.1 + p.2.2 * q.2.2

noncomputable def unitSphere : Set (ℝ × ℝ × ℝ) :=
  {u : ℝ × ℝ × ℝ | dot3 u u = 1}

noncomputable def centerOfMassHeight (S : Set (ℝ × ℝ × ℝ)) (u : ℝ × ℝ × ℝ) : ℝ :=
  sSup ((fun q => dot3 q u) '' S) - dot3 (centroid S) u

noncomputable def IsStableEquilibrium (a b : ℝ) : Prop :=
  let S := semiEllipsoid a b
  let v := vertex a
  ∃ u₀ : ℝ × ℝ × ℝ,
    u₀ ∈ unitSphere ∧
    v ∈ S ∧
    (∀ q : ℝ × ℝ × ℝ, q ∈ S → dot3 q u₀ ≤ dot3 v u₀) ∧
    ∃ ε : ℝ, 0 < ε ∧
      ∀ u : ℝ × ℝ × ℝ, u ∈ unitSphere → u ≠ u₀ → dist u u₀ < ε →
        centerOfMassHeight S u₀ < centerOfMassHeight S u

noncomputable abbrev answer : ℝ → ℝ → Prop :=
  fun a b => b * Real.sqrt 8 ≥ a * Real.sqrt 5

theorem statement (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    IsStableEquilibrium a b ↔ answer a b := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℝ, 0 < a ∧ 0 < b :=
  ⟨1, 1, by norm_num, by norm_num⟩

end PA
