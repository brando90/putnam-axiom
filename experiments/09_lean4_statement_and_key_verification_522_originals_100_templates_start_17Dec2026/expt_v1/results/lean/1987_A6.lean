import Mathlib

open scoped BigOperators

namespace PA

-- @@core
def a (n : ℕ) : ℕ := (Nat.digits 3 n).count 0

def Converges (x : ℝ) : Prop :=
  ∃ L : ℝ, Filter.Tendsto
    (fun N : ℕ => ∑ k ∈ Finset.range N,
      x ^ a (k + 1) / ((k + 1 : ℕ) : ℝ) ^ 3)
    Filter.atTop (nhds L)

noncomputable abbrev answer : ℝ := 25

theorem statement : IsLUB {x : ℝ | Converges x} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
