import Mathlib

open Real

namespace PA

-- @@core
/-- `f` admits antiderivatives `F` (of `f`) and `G` (of `f^n`) with `G = F^n` everywhere. -/
def Good (n : ℕ) (f : ℝ → ℝ) : Prop :=
  Continuous f ∧ ∃ F G : ℝ → ℝ, (∀ x, HasDerivAt F (f x) x) ∧
    (∀ x, HasDerivAt G (f x ^ n) x) ∧ ∀ x, G x = F x ^ n

/-- Proposed key for integer `n ≥ 2`: `f x = C e^{B x}` with `B^(n-1) = n`
(so `B = A = n^{1/(n-1)}` for even `n`, and `B = ±A` for odd `n`; `C = 0` is the zero solution). -/
theorem statement (n : ℕ) (hn : 2 ≤ n) (f : ℝ → ℝ) :
    Good n f ↔ ∃ C B : ℝ, B ^ (n - 1) = (n : ℝ) ∧ f = fun x => C * Real.exp (B * x) := by sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 ≤ n ∧ ∃ f : ℝ → ℝ, Good n f := by
  refine ⟨2, le_rfl, fun _ => 0, continuous_const, fun _ => 0, fun _ => 0,
    fun x => ?_, fun x => ?_, fun x => ?_⟩
  · exact hasDerivAt_const x (0:ℝ)
  · simpa using hasDerivAt_const x (0:ℝ)
  · simp

end PA
