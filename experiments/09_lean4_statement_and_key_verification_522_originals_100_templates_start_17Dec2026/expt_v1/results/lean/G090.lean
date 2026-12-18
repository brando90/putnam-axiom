import Mathlib

open Finset

namespace PA

-- @@core

/-- The set A: integers n with 1 ≤ n ≤ 2021 and gcd(n, 2021) = 1. -/
def A : Finset ℕ := (Finset.Icc 1 2021).filter (fun n => Nat.Coprime n 2021)

/-- S(j) = ∑_{n ∈ A} n^j, for nonnegative integers j. -/
def S (j : ℕ) : ℕ := ∑ n ∈ A, n ^ j

/-- Every template parameter is a variable letter, so the domain is trivial. -/
def Dom : Prop := True

/-- The stored key, a constant. -/
noncomputable abbrev answer : ℕ := 2020

theorem statement (h : Dom) :
    IsGreatest {j : ℕ | j < 2021 ∧ 2021 ∣ S j} answer := by sorry

-- @@nonvac
example : True := trivial
