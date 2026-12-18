import Mathlib

open Finset

namespace PA

-- @@core

/-- Reference key: (n^2 - 1)/4 for odd n. -/
noncomputable abbrev answer (n : ℕ) : ℝ := ((n : ℝ) ^ 2 - 1) / 4

/-- The set of all values of `∑_{i<j} |x_i - x_j|` over `x ∈ [0,1]^n`. -/
def pairSums (n : ℕ) : Set ℝ :=
  {s | ∃ x : Fin n → ℝ, (∀ k, 0 ≤ x k ∧ x k ≤ 1) ∧
    s = ∑ p ∈ (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2)), |x p.1 - x p.2|}

theorem statement (n : ℕ) (hn : 0 < n) (hodd : Odd n) :
    IsGreatest (pairSums n) (answer n) := by sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 0 < n ∧ Odd n := ⟨1, Nat.one_pos, odd_one⟩

end PA
