import Mathlib

open Finset

namespace PA

-- @@core
/-- `a n` is the number of sets `S` of positive integers with `∑_{k ∈ S} F_k = n`.
Only finite sets can have a finite sum, so we count finsets. Mathlib's `Nat.fib` has
`fib 1 = 1`, `fib 2 = 1`, and `fib (k+2) = fib (k+1) + fib k`. -/
noncomputable def a (n : ℕ) : ℕ :=
  Set.ncard {S : Finset ℕ | (∀ k ∈ S, 0 < k) ∧ ∑ k ∈ S, Nat.fib k = n}

noncomputable abbrev answer : ℕ := Nat.fib 4040 - 1

theorem statement : IsGreatest {n : ℕ | a n = 2020} answer := by sorry

-- @@nonvac
example : True := trivial

end PA
