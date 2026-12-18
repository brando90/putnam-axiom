import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- `p n` is the probability that the running total of fair six-sided die rolls
lands exactly on `n`. A run of `k` rolls `f : Fin k → Fin 6` (face = `f i + 1`)
whose sum is exactly `n` has probability `(1/6)^k`. These events are disjoint:
the first `k` rolls sum to `n` for at most one `k`, because every face is
positive. So `p n` is their sum. Such a run has `k ≤ n`. -/
noncomputable def p (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (n + 1),
    ∑ f ∈ (Finset.univ.filter
        (fun f : Fin k → Fin 6 => (∑ i, ((f i : ℕ) + 1)) = n)),
      (1 / 6 : ℝ) ^ k

noncomputable abbrev answer : ℝ := 2 / 7

theorem statement : Tendsto p atTop (𝓝 answer) := by sorry

-- @@nonvac

example : True := trivial

end PA
