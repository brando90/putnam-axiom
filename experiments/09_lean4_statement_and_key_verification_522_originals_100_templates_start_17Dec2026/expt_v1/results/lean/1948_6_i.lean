import Mathlib

open Real

namespace PA

-- @@core
/-- The stored key, as a function of `x`: arcsin x / √(1 - x²). -/
noncomputable abbrev answer : ℝ → ℝ := fun x => Real.arcsin x / Real.sqrt (1 - x ^ 2)

/-- Term n of the series: (2·4·…·(2n))/(3·5·…·(2n+1)) · x^(2n+1).
    When n = 0 the product is empty, so the term is x. -/
noncomputable def term (x : ℝ) (n : ℕ) : ℝ :=
  (∏ k ∈ Finset.range n, ((2 * (k : ℝ) + 2) / (2 * (k : ℝ) + 3))) * x ^ (2 * n + 1)

/-- The series converges to `answer x` for every x in its interval of convergence (-1, 1). -/
theorem statement : ∀ x : ℝ, -1 < x → x < 1 → HasSum (term x) (answer x) := by sorry

-- @@nonvac
theorem nonvacuity : ∃ x : ℝ, -1 < x ∧ x < 1 := ⟨0, by norm_num, by norm_num⟩

end PA
