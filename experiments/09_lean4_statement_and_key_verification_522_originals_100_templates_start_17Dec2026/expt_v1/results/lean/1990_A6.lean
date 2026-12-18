import Mathlib

open Finset

namespace PA

-- @@core
/-- A pair (S, T) of subsets of {1, …, n} is admissible if every s ∈ S satisfies
s > |T| and every t ∈ T satisfies t > |S|. -/
def admissible (S T : Finset ℕ) : Prop :=
  (∀ s ∈ S, T.card < s) ∧ (∀ t ∈ T, S.card < t)

instance (S T : Finset ℕ) : Decidable (admissible S T) := by
  unfold admissible; infer_instance

noncomputable abbrev answer : ℕ := 17711

theorem statement :
    (((Finset.Icc 1 10).powerset ×ˢ (Finset.Icc 1 10).powerset).filter
      (fun p : Finset ℕ × Finset ℕ => admissible p.1 p.2)).card = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
