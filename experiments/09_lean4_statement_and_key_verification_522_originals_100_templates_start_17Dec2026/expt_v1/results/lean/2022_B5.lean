import Mathlib

open scoped BigOperators

namespace PA

-- @@core
-- Labels 0, 1, 2 represent outcomes -1, 0, 1.
def outcome (x : Fin 3) : ℤ := (x.val : ℤ) - 1

noncomputable def mass (p : ℝ) (x : Fin 3) : ℝ :=
  if x = 1 then 1 - 2 * p else p

-- Sum the independent product probabilities over the specified event.
noncomputable def probability (p : ℝ) {n : ℕ}
    (b : ℤ) (a : Fin n → ℤ) : ℝ :=
  ∑ x : Fin n → Fin 3,
    if (∑ i : Fin n, a i * outcome (x i)) = b
    then ∏ i : Fin n, mass p (x i)
    else 0

noncomputable abbrev answer : ℝ := 1 / 4

theorem statement :
    IsGreatest
      {p : ℝ | 0 ≤ p ∧ p ≤ 1 / 2 ∧
        ∀ n : ℕ, 0 < n → ∀ (a : Fin n → ℤ) (b : ℤ),
          probability p b a ≤ probability p 0 a}
      answer := by
  sorry

-- @@nonvac
-- The closed extremal statement has no external hypotheses.
example : True := trivial

end PA
