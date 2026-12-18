import Mathlib

namespace PA

-- @@core
abbrev Point := EuclideanSpace ℝ (Fin 2)

def unitSquare : Set Point :=
  {p | 0 ≤ p 0 ∧ p 0 ≤ 1 ∧ 0 ≤ p 1 ∧ p 1 ≤ 1}

def IsPartition (S T : Set Point) : Prop :=
  S.Nonempty ∧ T.Nonempty ∧ Disjoint S T ∧ S ∪ T = unitSquare

noncomputable abbrev answer : ℝ := Real.sqrt 5 / 2

theorem statement :
    IsLeast {d : ℝ | ∃ S T : Set Point,
      IsPartition S T ∧ max (Metric.diam S) (Metric.diam T) = d}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ S T : Set Point, IsPartition S T := by
  let S : Set Point := {p | p ∈ unitSquare ∧ p 0 ≤ 1 / 2}
  let T : Set Point := {p | p ∈ unitSquare ∧ 1 / 2 < p 0}
  refine ⟨S, T, ?_, ?_, ?_, ?_⟩
  · refine ⟨0, ?_⟩
    norm_num [S, unitSquare]
  · refine ⟨WithLp.toLp 2 ![1, 0], ?_⟩
    norm_num [T, unitSquare]
  · rw [Set.disjoint_left]
    intro p hpS hpT
    exact (not_lt_of_ge hpS.2) hpT.2
  · ext p
    change (p ∈ unitSquare ∧ p 0 ≤ 1 / 2) ∨
      (p ∈ unitSquare ∧ 1 / 2 < p 0) ↔ p ∈ unitSquare
    constructor
    · rintro (h | h) <;> exact h.1
    · intro h
      rcases le_or_gt (p 0) (1 / 2) with hp | hp
      · exact Or.inl ⟨h, hp⟩
      · exact Or.inr ⟨h, hp⟩

end PA
