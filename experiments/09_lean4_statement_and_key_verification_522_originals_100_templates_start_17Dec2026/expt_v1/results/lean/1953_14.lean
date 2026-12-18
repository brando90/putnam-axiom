import Mathlib

open Filter Topology

namespace PA

-- @@core
/-- Increasing positive integers whose alternating reciprocal-product
series converges to `w`. -/
def IsExpansion (w : ℝ) (p : ℕ → ℤ) : Prop :=
  1 ≤ p 0 ∧ StrictMono p ∧
  Tendsto (fun N : ℕ => ∑ n ∈ Finset.range N,
      (-1 : ℝ) ^ n / ∏ i ∈ Finset.range (n + 1), (p i : ℝ))
    atTop (𝓝 w)

noncomputable abbrev answer : ℤ := 12

theorem statement :
    (∀ w : ℝ, Irrational w → 0 < w → w < 1 →
      ∃! p : ℕ → ℤ, IsExpansion w p) ∧
    (∀ p : ℕ → ℤ, IsExpansion (Real.sqrt 2 / 2) p →
      p 0 + p 1 + p 2 = answer) := by
  sorry

-- @@nonvac
-- The statement has no external hypotheses.
example : True := trivial

end PA
