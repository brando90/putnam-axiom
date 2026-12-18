import Mathlib

open Real

namespace PA

-- @@core
/-- `f` admits antiderivatives `F` (of `f`) and `G` (of `f^n`) with `G = F^n` everywhere. -/
def Good (n : ℕ) (f : ℝ → ℝ) : Prop :=
  Continuous f ∧ ∃ F G : ℝ → ℝ, (∀ x, HasDerivAt F (f x) x) ∧
    (∀ x, HasDerivAt G (f x ^ n) x) ∧ ∀ x, G x = F x ^ n

/-- Stored key `c A e^{A x}` with `A = n^{1/(n-1)}`. -/
noncomputable abbrev answer (n : ℕ) (c : ℝ) : ℝ → ℝ :=
  fun x => c * ((n : ℝ) ^ (1 / ((n : ℝ) - 1))) * Real.exp (((n : ℝ) ^ (1 / ((n : ℝ) - 1))) * x)

theorem statement (n : ℕ) (hn : 2 ≤ n) (f : ℝ → ℝ) :
    Good n f ↔ ∃ c : ℝ, f = answer n c := by sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 ≤ n ∧ ∃ f : ℝ → ℝ, Good n f := by
  refine ⟨2, le_rfl, fun _ => 0, continuous_const, fun _ => 0, fun _ => 0,
    fun x => ?_, fun x => ?_, fun x => ?_⟩
  · exact hasDerivAt_const x (0:ℝ)
  · simpa using hasDerivAt_const x (0:ℝ)
  · simp

end PA
