import Mathlib

open Finset

namespace PA

-- @@core
def A : Finset ℤ :=
  (Finset.Icc 1 2021).filter (fun n => Int.gcd n 2021 = 1)

def S (j : ℕ) : ℤ := ∑ n ∈ A, n ^ j

noncomputable abbrev answer : ℕ := 2020

theorem statement :
    IsGreatest {j : ℕ | j < 2021 ∧ (2021 : ℤ) ∣ S j} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
