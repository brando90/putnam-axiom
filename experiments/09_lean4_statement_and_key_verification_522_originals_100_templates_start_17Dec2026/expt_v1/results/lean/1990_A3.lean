import Mathlib

namespace PA

-- @@core
def cross (a b c : ℤ × ℤ) : ℤ :=
  (b.1 - a.1) * (c.2 - a.2) - (b.2 - a.2) * (c.1 - a.1)

-- Counterclockwise boundary order; Fin addition makes the edges cyclic.
def IsLatticePentagon (v : Fin 5 → ℤ × ℤ) : Prop :=
  Function.Injective v ∧
  (∀ i j k : Fin 5, i ≠ j → j ≠ k → k ≠ i →
    cross (v i) (v j) (v k) ≠ 0) ∧
  (∀ i j : Fin 5, j ≠ i → j ≠ i + 1 →
    0 < cross (v i) (v (i + 1)) (v j))

noncomputable def area (v : Fin 5 → ℤ × ℤ) : ℝ :=
  |((∑ i : Fin 5,
      ((v i).1 * (v (i + 1)).2 - (v i).2 * (v (i + 1)).1) : ℤ) : ℝ)| / 2

noncomputable abbrev answer : ℝ := 5 / 2

theorem statement :
    IsLeast {a : ℝ | ∃ v : Fin 5 → ℤ × ℤ,
      IsLatticePentagon v ∧ area v = a} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ v : Fin 5 → ℤ × ℤ, IsLatticePentagon v := by
  refine ⟨![(0, 0), (1, 0), (2, 1), (1, 2), (0, 1)], ?_⟩
  unfold IsLatticePentagon Function.Injective
  decide

end PA
