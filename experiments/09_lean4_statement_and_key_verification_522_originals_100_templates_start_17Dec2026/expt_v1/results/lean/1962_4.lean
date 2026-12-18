import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 2

theorem statement :
    IsLeast {M : ℝ | ∀ I : Set ℝ, I.OrdConnected → (∃ a b : ℝ, b - a ≥ 2 ∧ Set.Ioo a b ⊆ I) →
      ∀ f : ℝ → ℝ,
      DifferentiableOn ℝ f I → DifferentiableOn ℝ (derivWithin f I) I →
      (∀ x ∈ I, |f x| ≤ 1) →
      (∀ x ∈ I, |derivWithin (derivWithin f I) I x| ≤ 1) →
      ∀ x ∈ I, |derivWithin f I x| ≤ M} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (I : Set ℝ) (f : ℝ → ℝ), I.OrdConnected ∧
    (∃ a b : ℝ, b - a ≥ 2 ∧ Set.Ioo a b ⊆ I) ∧
    DifferentiableOn ℝ f I ∧ DifferentiableOn ℝ (derivWithin f I) I ∧
    (∀ x ∈ I, |f x| ≤ 1) ∧
    (∀ x ∈ I, |derivWithin (derivWithin f I) I x| ≤ 1) := by
  refine ⟨Set.univ, fun _ => 0, Set.ordConnected_univ, ⟨0, 2, by norm_num, Set.subset_univ _⟩,
    differentiableOn_const _, ?_, ?_, ?_⟩
  · simp [derivWithin_univ]
  · intro x _; simp
  · intro x _; simp [derivWithin_univ]

end PA
