import Mathlib
open Real Filter Topology

namespace PA

-- @@core
/-- The improper integral `∫_b^∞ (√(√(x+a)-√x) - √(√x-√(x-b))) dx` converges. -/
def conv (a b : ℕ) : Prop :=
  ∃ L : ℝ, Tendsto (fun T : ℝ =>
    ∫ x in (b : ℝ)..T, (Real.sqrt (Real.sqrt (x + a) - Real.sqrt x)
      - Real.sqrt (Real.sqrt x - Real.sqrt (x - b)))) atTop (𝓝 L)

/-- Code `n` (via `Nat.unpair`) encodes a pair `(a,b)` of positive integers with convergent integral. -/
def good (n : ℕ) : Prop :=
  0 < (Nat.unpair n).1 ∧ 0 < (Nat.unpair n).2 ∧ conv (Nat.unpair n).1 (Nat.unpair n).2

/-- Sum of the coordinates of the first `k` qualifying pairs, ordered by their `Nat.pair` code. -/
noncomputable def S (k : ℕ) : ℕ :=
  ∑ i ∈ Finset.range k, ((Nat.unpair (Nat.nth good i)).1 + (Nat.unpair (Nat.nth good i)).2)

noncomputable abbrev answer : ℕ → ℕ := fun k => k * (k + 1)

theorem statement : ∀ k : ℕ, S k = answer k := by sorry

-- @@nonvac
-- `statement` has no hypotheses.
example : True := trivial

end PA
