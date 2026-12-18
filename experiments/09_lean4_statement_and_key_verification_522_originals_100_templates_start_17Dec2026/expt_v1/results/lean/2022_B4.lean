import Mathlib
open Finset
namespace PA
-- @@core
/-- Three reals form a 3-term arithmetic progression when arranged in increasing order
(for distinct reals: one of them is the average of the other two). -/
def IsAP3 (a b c : ℝ) : Prop :=
  2 * a = b + c ∨ 2 * b = a + c ∨ 2 * c = a + b

/-- The set of integers `n ≥ 4` admitting pairwise distinct reals `x_0, …, x_{n-1}` such that
every cyclic triple `{x_i, x_{i+1}, x_{i+2}}` (indices mod `n`) is a 3-term AP. -/
def good : Set ℕ :=
  {n | 4 ≤ n ∧ ∃ x : ℕ → ℝ, Set.InjOn x (Set.Iio n) ∧
      ∀ i < n, IsAP3 (x i) (x ((i + 1) % n)) (x ((i + 2) % n))}

noncomputable abbrev answer : ℕ → ℝ := fun k => 3 * k * (k + 5) / 2

theorem statement (k : ℕ) :
    (∑ i ∈ range k, (Nat.nth (· ∈ good) i : ℝ)) = answer k := by sorry
-- @@nonvac
example : True := trivial
end PA
