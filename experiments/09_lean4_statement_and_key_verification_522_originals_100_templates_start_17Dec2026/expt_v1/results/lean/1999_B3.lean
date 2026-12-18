import Mathlib

open Filter
open scoped Topology

namespace PA

-- @@core
def A : Set (ℝ × ℝ) :=
  {p | 0 ≤ p.1 ∧ p.1 < 1 ∧ 0 ≤ p.2 ∧ p.2 < 1}

def Indices :=
  {p : ℕ × ℕ //
    0 < p.1 ∧ 0 < p.2 ∧ p.2 ≤ 2 * p.1 ∧ p.1 ≤ 2 * p.2}

noncomputable def S (x y : ℝ) : ℝ :=
  ∑' p : Indices, x ^ p.val.1 * y ^ p.val.2

noncomputable abbrev answer : ℝ := 3

theorem statement :
    Tendsto (fun p : ℝ × ℝ =>
      (1 - p.1 * p.2 ^ 2) * (1 - p.1 ^ 2 * p.2) * S p.1 p.2)
      (𝓝[A] ((1, 1) : ℝ × ℝ)) (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
