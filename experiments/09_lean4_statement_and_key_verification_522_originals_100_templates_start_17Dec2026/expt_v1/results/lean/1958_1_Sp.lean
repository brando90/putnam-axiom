import Mathlib

open Finset

namespace PA

-- @@core
def f : ℕ → ℕ → ℕ
  | 0, _ => 0
  | _, 0 => 0
  | 1, _ + 1 => 1
  | _ + 2, 1 => 1
  | m + 2, n + 2 =>
      f (m + 1) (n + 2) + f (m + 1) (n + 1) + f (m + 2) (n + 1)
termination_by m n => m + n
decreasing_by all_goals omega

def S (n : ℕ) : ℕ :=
  ∑ a ∈ Finset.Icc 1 (n - 1), f a (n - a)

noncomputable abbrev answer (s : ℕ → ℕ) (n : ℕ) : ℕ :=
  2 * s (n + 1) + s n

theorem statement (n : ℕ) (hn : 2 ≤ n) :
    S (n + 2) = answer S n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 ≤ n := by
  exact ⟨2, le_rfl⟩

end PA
