import Mathlib

namespace PA

-- @@core
/-- The set of linear partitions of `S`, each an unordered pair `{A, B}`. -/
def linearPartitions (S : Finset (ℝ × ℝ)) : Set (Sym2 (Finset (ℝ × ℝ))) :=
  {p | ∃ A B : Finset (ℝ × ℝ), p = s(A, B) ∧ A ∪ B = S ∧ A ∩ B = ∅ ∧
    ∃ a b c : ℝ, (a ≠ 0 ∨ b ≠ 0) ∧
      (∀ x ∈ A, a * x.1 + b * x.2 + c > 0) ∧ (∀ x ∈ B, a * x.1 + b * x.2 + c < 0)}

/-- `L_S`, the number of linear partitions of `S`. -/
noncomputable def L (S : Finset (ℝ × ℝ)) : ℕ := (linearPartitions S).ncard

noncomputable abbrev answer : ℕ → ℕ := fun n => n.choose 2 + 1

theorem statement (n : ℕ) (hn : 0 < n) :
    IsGreatest {m : ℕ | ∃ S : Finset (ℝ × ℝ), S.card = n ∧ m = L S} (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
