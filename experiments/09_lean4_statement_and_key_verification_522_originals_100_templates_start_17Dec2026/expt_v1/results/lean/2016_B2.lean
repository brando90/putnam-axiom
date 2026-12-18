import Mathlib

open Filter

namespace PA

-- @@core
def Squarish (n : ℕ) : Prop :=
  0 < n ∧
    ((∃ k : ℕ, n = k ^ 2) ∨
      ∃ k d : ℕ, Nat.dist n (k ^ 2) = d ^ 2 ∧
        ∀ j : ℕ, Nat.dist n (k ^ 2) ≤ Nat.dist n (j ^ 2))

noncomputable def S (N : ℕ) : ℕ := by
  classical
  exact ((Finset.Icc 1 N).filter Squarish).card

noncomputable abbrev answer : ℝ := 1

theorem statement :
    {p : ℝ | ∃ α β : ℝ, 0 < α ∧ 0 < β ∧
      Tendsto (fun N : ℕ => (S N : ℝ) / Real.rpow (N : ℝ) α)
        atTop (nhds β) ∧ p = α * β} = {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
