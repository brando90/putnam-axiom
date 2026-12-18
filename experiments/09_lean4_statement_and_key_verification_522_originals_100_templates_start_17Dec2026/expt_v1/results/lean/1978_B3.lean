import Mathlib

open Polynomial Filter Topology

namespace PA

-- @@core
def FollowsRecurrence (Q : ℕ → Polynomial ℝ) : Prop :=
  Q 1 = 1 + X ∧
  Q 2 = 1 + C 2 * X ∧
  ∀ m : ℕ, 1 ≤ m →
    Q (2 * m + 1) =
      Q (2 * m) + C ((m : ℝ) + 1) * X * Q (2 * m - 1) ∧
    Q (2 * m + 2) =
      Q (2 * m + 1) + C ((m : ℝ) + 1) * X * Q (2 * m)

noncomputable abbrev answer : ℝ := 0

-- x n represents the source's x_{n+1}; Q 0 is unused.
theorem statement :
    ∃ (Q : ℕ → Polynomial ℝ) (x : ℕ → ℝ),
      FollowsRecurrence Q ∧
      (∀ n : ℕ, IsGreatest {t : ℝ | (Q (n + 1)).eval t = 0} (x n)) ∧
      StrictMono x ∧
      Tendsto x atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
