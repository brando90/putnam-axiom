import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (p : ℕ) : ℕ := (p + 3) / 4

theorem statement (p : ℕ) (hp : Nat.Prime p) (hodd : Odd p) :
    (Set.range (fun x : ZMod p => x ^ 2) ∩
      Set.range (fun y : ZMod p => y ^ 2 + 1)).ncard = answer p := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, Nat.Prime p ∧ Odd p := by
  exact ⟨3, by norm_num, ⟨1, by norm_num⟩⟩

end PA
