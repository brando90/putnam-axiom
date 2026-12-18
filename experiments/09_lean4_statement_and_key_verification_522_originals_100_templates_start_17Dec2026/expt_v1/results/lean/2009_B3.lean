import Mathlib
open scoped BigOperators

namespace PA

-- @@core
def Mediocre (S : Finset ℕ) : Prop :=
  ∀ a ∈ S, ∀ b ∈ S, 2 ∣ a + b → (a + b) / 2 ∈ S

noncomputable def A (n : ℕ) : ℕ := by
  classical
  exact ((Finset.Icc 1 n).powerset.filter Mediocre).card

def Qualifies (n : ℕ) : Prop :=
  0 < n ∧ (A (n + 2) : ℤ) - 2 * (A (n + 1) : ℤ) + (A n : ℤ) = 1

noncomputable abbrev answer : ℕ := 2036

theorem statement :
    {t : ℕ | ∃ S : Finset ℕ,
      S.card = 10 ∧
      (∀ n ∈ S, Qualifies n) ∧
      (∀ n ∈ S, ∀ m : ℕ, Qualifies m → m < n → m ∈ S) ∧
      (∑ n ∈ S, n) = t} = {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
