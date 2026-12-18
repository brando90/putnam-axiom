import Mathlib

namespace PA

-- @@core
abbrev Point := Fin 3 → ℝ

def S : Set Point :=
  {p | 0 ≤ p 0 ∧ 0 ≤ p 1 ∧ 0 ≤ p 2 ∧
    p 0 + p 1 + p 2 ≤ 11 ∧
    2 * p 0 + 4 * p 1 + 3 * p 2 ≤ 36 ∧
    2 * p 0 + 3 * p 2 ≤ 24}

def vertices : Set Point := S.extremePoints ℝ

-- Edges are nondegenerate segments obtained as entire supporting-plane sections.
def edges : Set (Set Point) :=
  {E | ∃ a b : Point, a ≠ b ∧ E = segment ℝ a b ∧
    ∃ (l : Point →ₗ[ℝ] ℝ) (c : ℝ), l ≠ 0 ∧
      (∀ p ∈ S, l p ≤ c) ∧ E = {p ∈ S | l p = c}}

noncomputable abbrev answer : ℕ := 18

theorem statement :
    vertices.Finite ∧ edges.Finite ∧
      vertices.ncard + edges.ncard = answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ p : Point, p ∈ S := by
  refine ⟨0, ?_⟩
  norm_num [S]

end PA
