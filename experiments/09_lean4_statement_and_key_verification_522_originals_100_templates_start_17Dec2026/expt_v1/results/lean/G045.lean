import Mathlib

open Real

namespace PA

-- @@core
/-- Area of the triangle with vertices `P Q R` in the Euclidean plane (shoelace formula). -/
noncomputable def triArea (P Q R : EuclideanSpace ℝ (Fin 2)) : ℝ :=
  |(Q 0 - P 0) * (R 1 - P 1) - (R 0 - P 0) * (Q 1 - P 1)| / 2

/-- All template parameters are vertex/point letters (rename-only), so the domain is trivial. -/
def Dom : Prop := True

/-- The stored key `1/4`. -/
noncomputable abbrev answer : ℝ := 1 / 4

/-- The set of `n` such that `area XYZ ≥ n · area ABC` for every (nondegenerate) triangle `ABC`
and every choice of `X ∈ BC`, `Y ∈ CA`, `Z ∈ AB` with `BX ≤ XC`, `CY ≤ YA`, `AZ ≤ ZB`. -/
def admissible : Set ℝ :=
  {n : ℝ | ∀ A B C X Y Z : EuclideanSpace ℝ (Fin 2),
    triArea A B C ≠ 0 →
    X ∈ segment ℝ B C → Y ∈ segment ℝ C A → Z ∈ segment ℝ A B →
    dist B X ≤ dist X C → dist C Y ≤ dist Y A → dist A Z ≤ dist Z B →
    n * triArea A B C ≤ triArea X Y Z}

/- NOTE: this formalizes the ORIGINAL wording ("largest n for which this holds for every such
triangle and choice of points"), which is also the wording of released rows R1-R5. The generator's
`functional_q` (draws D1-D6) asks instead for "the lowest non-zero value of n". Read literally, that
question has no answer: `admissible = Set.Iic (1/4)`, so its nonzero part has no least element.
This is flagged as a generator defect. Under the charitable reading "n = area XYZ / area ABC, find
its least value", the answer is again 1/4 (the minimum ratio), so it matches this statement. -/
theorem statement (h : Dom) : IsGreatest admissible answer := by sorry

-- @@nonvac
theorem nonvacuity : Dom := trivial

/-- Sanity: the hypotheses inside `admissible` are satisfiable. -/
example : ∃ A B C X Y Z : EuclideanSpace ℝ (Fin 2),
    triArea A B C ≠ 0 ∧
    X ∈ segment ℝ B C ∧ Y ∈ segment ℝ C A ∧ Z ∈ segment ℝ A B ∧
    dist B X ≤ dist X C ∧ dist C Y ≤ dist Y A ∧ dist A Z ≤ dist Z B := by
  refine ⟨!₂[0, 0], !₂[1, 0], !₂[0, 1], !₂[1, 0], !₂[0, 1], !₂[0, 0], ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp [triArea]
  · exact left_mem_segment ℝ _ _
  · exact left_mem_segment ℝ _ _
  · exact left_mem_segment ℝ _ _
  · simp
  · simp
  · simp

end PA
