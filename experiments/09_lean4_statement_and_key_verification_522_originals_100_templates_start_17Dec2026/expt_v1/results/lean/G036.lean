import Mathlib

open Filter Topology

namespace PA

-- @@core
/-- Every template parameter (the sequence letter `T` and the index letter `n`) only renames a
variable, so the domain is trivial and the answer is a constant. -/
def Dom : Prop := True

noncomputable abbrev answer : ℝ := 2

/-- A real sequence `T : ℕ → ℝ`, used only at indices `n ≥ 1`, with `T n * T (n+1) = n` for all
`n ≥ 1` and `T n / T (n+1) → 1`, must satisfy `π * T 1 ^ 2 = answer`. -/
theorem statement (h : Dom) :
    ∀ T : ℕ → ℝ,
      (∀ n : ℕ, 1 ≤ n → T n * T (n + 1) = (n : ℝ)) →
      Tendsto (fun n : ℕ => T n / T (n + 1)) atTop (𝓝 1) →
      Real.pi * T 1 ^ 2 = answer := by
  sorry

-- @@nonvac
-- No proved witness is given. A witness exists: T n = √2 · Γ((n+1)/2) / Γ(n/2). It satisfies
-- T n · T (n+1) = n (from Γ(x+1) = x Γ(x)), and T n / T (n+1) → 1 follows from Gautschi/Wallis
-- asymptotics for Γ(x+1/2)/Γ(x). Proving that limit inside Mathlib v4.22.0 would take a long
-- Gamma-asymptotics argument, so this region holds only this comment.
