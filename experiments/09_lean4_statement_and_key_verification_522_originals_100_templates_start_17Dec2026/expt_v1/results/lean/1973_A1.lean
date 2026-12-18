import Mathlib

namespace PA

-- @@core
/-- Area of the triangle with vertices `P Q R` in the Euclidean plane. -/
noncomputable def triArea (P Q R : EuclideanSpace ℝ (Fin 2)) : ℝ :=
  |(Q 0 - P 0) * (R 1 - P 1) - (R 0 - P 0) * (Q 1 - P 1)| / 2

noncomputable abbrev answer : ℝ := 1 / 4

theorem statement :
    IsGreatest
      {n : ℝ | ∀ A B C X Y Z : EuclideanSpace ℝ (Fin 2),
        triArea A B C ≠ 0 →
        X ∈ segment ℝ B C → Y ∈ segment ℝ C A → Z ∈ segment ℝ A B →
        dist B X ≤ dist X C → dist C Y ≤ dist Y A → dist A Z ≤ dist Z B →
        triArea X Y Z ≥ n * triArea A B C}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ A B C X Y Z : EuclideanSpace ℝ (Fin 2),
    triArea A B C ≠ 0 ∧
    X ∈ segment ℝ B C ∧ Y ∈ segment ℝ C A ∧ Z ∈ segment ℝ A B ∧
    dist B X ≤ dist X C ∧ dist C Y ≤ dist Y A ∧ dist A Z ≤ dist Z B := by
  refine ⟨0, EuclideanSpace.single 0 1, EuclideanSpace.single 1 1,
    EuclideanSpace.single 0 1, EuclideanSpace.single 1 1, 0, ?_, left_mem_segment _ _ _,
    left_mem_segment _ _ _, left_mem_segment _ _ _, ?_, ?_, ?_⟩
  · simp [triArea]
  · simp
  · simp
  · simp

end PA
