import Mathlib

namespace PA

-- @@core
/-- Cross product of `b - a` and `c - a`. -/
def cross (a b c : ℝ × ℝ) : ℝ :=
  (b.1 - a.1) * (c.2 - a.2) - (b.2 - a.2) * (c.1 - a.1)

/-- `v 0, …, v (n-1)` (cyclic, successor `finRotate n`) are the vertices (corners), in order,
of a convex polygon: for every side, all other vertices lie strictly on one fixed side of
its line (counterclockwise or clockwise). Strictness says each listed vertex is a genuine
corner, so the sides are the polygon's maximal boundary segments. It also rules out
degenerate or repeated traversals. -/
def IsConvexPolygon (n : ℕ) (v : Fin n → ℝ × ℝ) : Prop :=
  3 ≤ n ∧
  ((∀ i j : Fin n, j ≠ i → j ≠ finRotate n i → 0 < cross (v i) (v (finRotate n i)) (v j)) ∨
   (∀ i j : Fin n, j ≠ i → j ≠ finRotate n i → cross (v i) (v (finRotate n i)) (v j) < 0))

/-- Sum of the squares of the side lengths. -/
noncomputable def sumSqSides (n : ℕ) (v : Fin n → ℝ × ℝ) : ℝ :=
  ∑ i : Fin n, (((v (finRotate n i)).1 - (v i).1) ^ 2 + ((v (finRotate n i)).2 - (v i).2) ^ 2)

noncomputable abbrev answer : ℝ := 4

theorem statement :
    IsGreatest {s : ℝ | ∃ (n : ℕ) (v : Fin n → ℝ × ℝ), IsConvexPolygon n v ∧
      (∀ i, v i ∈ Set.Icc (0 : ℝ) 1 ×ˢ Set.Icc (0 : ℝ) 1) ∧ s = sumSqSides n v} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (v : Fin n → ℝ × ℝ), IsConvexPolygon n v ∧
    (∀ i, v i ∈ Set.Icc (0 : ℝ) 1 ×ˢ Set.Icc (0 : ℝ) 1) := by
  refine ⟨4, ![(0, 0), (1, 0), (1, 1), (0, 1)], ⟨by norm_num, Or.inl ?_⟩, ?_⟩
  · intro i j hi hj
    fin_cases i <;> fin_cases j <;> simp_all [cross, finRotate_succ_apply]
  · intro i
    fin_cases i <;> simp [Prod.le_def]

end PA
