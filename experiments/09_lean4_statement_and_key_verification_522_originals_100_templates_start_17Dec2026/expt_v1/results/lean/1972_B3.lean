import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (G : Type*) [Group G] : G := 1

theorem statement {G : Type*} [Group G] (A B : G) (n : ℕ)
    (hn : 0 < n)
    (hrel : A * B * A = B * A ^ 2 * B)
    (hA : A ^ 3 = 1)
    (hB : B ^ (2 * n - 1) = 1) :
    B = answer G := by
  sorry

-- @@nonvac
theorem nonvacuity (G : Type*) [Group G] :
    ∃ (A B : G) (n : ℕ), 0 < n ∧
      A * B * A = B * A ^ 2 * B ∧
      A ^ 3 = 1 ∧ B ^ (2 * n - 1) = 1 := by
  refine ⟨1, 1, 1, by decide, ?_⟩
  simp

end PA
