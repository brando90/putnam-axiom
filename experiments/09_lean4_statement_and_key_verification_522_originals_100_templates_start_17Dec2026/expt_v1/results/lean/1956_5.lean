import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (n k : ℕ) : ℕ :=
  Nat.choose (n + 1 - k) k

def Unfriendly {n : ℕ} (s : Finset (Fin n)) : Prop :=
  ∀ i ∈ s, ∀ j ∈ s, i.val + 1 ≠ j.val

noncomputable def unfriendlyCount (n k : ℕ) : ℕ := by
  classical
  exact ((Finset.univ : Finset (Finset (Fin n))).filter
    (fun s => s.card = k ∧ Unfriendly s)).card

theorem statement (n k : ℕ) : unfriendlyCount n k = answer n k := by
  sorry

-- @@nonvac
example : True := trivial

end PA
