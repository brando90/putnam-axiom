import Mathlib

namespace PA

-- @@core
def Valid (ks : List ℕ) : Prop :=
  0 < ks.length ∧
  (∀ k ∈ ks, 0 < k) ∧
  ks.Pairwise (· ≤ ·) ∧
  ks.sum = 5 * ks.length - 4 ∧
  (ks.map (fun k => (1 : ℝ) / (k : ℝ))).sum = 1

noncomputable abbrev answer : ℕ := 36

theorem statement :
    {ks : List ℕ | Valid ks}.Finite ∧
    (∑ᶠ ks : {ks : List ℕ // Valid ks},
      (ks.val.length + ks.val.sum)) = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ ks : List ℕ, Valid ks := by
  refine ⟨[1], ?_⟩
  norm_num [Valid]

example : True := trivial

end PA
