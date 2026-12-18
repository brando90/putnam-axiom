import Mathlib

namespace PA

-- @@core
def oddBinomialCount (m : ℕ) : ℕ :=
  ((Finset.range (m + 1)).filter (fun k => Nat.choose m k % 2 = 1)).card

noncomputable abbrev answer : ℕ := 2

theorem statement :
    {n : ℕ | 0 < n ∧ ∀ m : ℕ, ∃ r : ℕ, oddBinomialCount m = n ^ r} =
      {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
