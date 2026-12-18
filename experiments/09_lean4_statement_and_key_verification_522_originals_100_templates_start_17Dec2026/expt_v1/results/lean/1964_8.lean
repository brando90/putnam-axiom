import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℕ := 2 ^ (n - 1)

/-- Fin n stands for an arbitrary n-element set (up to relabeling). Using a Finset of Finsets
makes the subsets distinct. `hmeet` is read inclusively: it covers A = B too, so every member is
nonempty. `hmax` says no other subset meets all the Aᵢ. -/
theorem statement (n : ℕ) (hn : 0 < n) (F : Finset (Finset (Fin n)))
    (hmeet : ∀ A ∈ F, ∀ B ∈ F, (A ∩ B).Nonempty)
    (hmax : ∀ X : Finset (Fin n), X ∉ F → ∃ A ∈ F, ¬ (X ∩ A).Nonempty) :
    F.card = answer n := by sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (F : Finset (Finset (Fin n))), 0 < n ∧
    (∀ A ∈ F, ∀ B ∈ F, (A ∩ B).Nonempty) ∧
    (∀ X : Finset (Fin n), X ∉ F → ∃ A ∈ F, ¬ (X ∩ A).Nonempty) := by
  refine ⟨1, {Finset.univ}, by norm_num, ?_, ?_⟩
  · decide
  · decide

end PA
