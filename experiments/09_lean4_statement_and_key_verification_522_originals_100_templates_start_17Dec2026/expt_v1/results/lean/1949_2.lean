import Mathlib
open MeasureTheory

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ := fun a b c => (a * b * c) ^ 2

theorem statement (a b c : ℝ) (v w : Fin 3 → EuclideanSpace ℝ (Fin 3))
    (hv : LinearIndependent ℝ v)
    (ha : ‖v 0‖ = a) (hb : ‖v 1‖ = b) (hc : ‖v 2‖ = c)
    (hw : ∀ i j, inner ℝ (v i) (w j) = if i = j then ‖v i‖ ^ 2 else 0) :
    (volume (parallelepiped v)).toReal * (volume (parallelepiped w)).toReal = answer a b c := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (a b c : ℝ) (v w : Fin 3 → EuclideanSpace ℝ (Fin 3)),
    LinearIndependent ℝ v ∧ ‖v 0‖ = a ∧ ‖v 1‖ = b ∧ ‖v 2‖ = c ∧
    (∀ i j, inner ℝ (v i) (w j) = if i = j then ‖v i‖ ^ 2 else 0) := by
  refine ⟨1, 1, 1, ⇑(EuclideanSpace.basisFun (Fin 3) ℝ), ⇑(EuclideanSpace.basisFun (Fin 3) ℝ),
    (EuclideanSpace.basisFun (Fin 3) ℝ).orthonormal.linearIndependent, ?_, ?_, ?_, ?_⟩
  · simp
  · simp
  · simp
  · intro i j
    simp only [EuclideanSpace.basisFun_apply, EuclideanSpace.inner_single_left,
      EuclideanSpace.single_apply, EuclideanSpace.norm_single]
    by_cases h : i = j
    · subst h; simp
    · simp [h]

end PA
