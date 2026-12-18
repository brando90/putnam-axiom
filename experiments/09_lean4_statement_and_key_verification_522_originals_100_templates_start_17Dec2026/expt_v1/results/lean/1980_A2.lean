import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (r s : ℕ) : ℕ :=
  (1 + 4 * r + 6 * r ^ 2) * (1 + 4 * s + 6 * s ^ 2)

def quadruples (r s : ℕ) : Set (Fin 4 → ℕ) :=
  {q | (∀ i, 0 < q i) ∧
    Nat.lcm (Nat.lcm (q 0) (q 1)) (q 2) = 3 ^ r * 7 ^ s ∧
    Nat.lcm (Nat.lcm (q 0) (q 1)) (q 3) = 3 ^ r * 7 ^ s ∧
    Nat.lcm (Nat.lcm (q 0) (q 2)) (q 3) = 3 ^ r * 7 ^ s ∧
    Nat.lcm (Nat.lcm (q 1) (q 2)) (q 3) = 3 ^ r * 7 ^ s}

theorem statement (r s : ℕ) (hr : 0 < r) (hs : 0 < s) :
    (quadruples r s).Finite ∧ (quadruples r s).ncard = answer r s := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ r s : ℕ, 0 < r ∧ 0 < s := by
  exact ⟨1, 1, by decide, by decide⟩

theorem admissible_witness : (fun _ : Fin 4 => 21) ∈ quadruples 1 1 := by
  norm_num [quadruples]

end PA
