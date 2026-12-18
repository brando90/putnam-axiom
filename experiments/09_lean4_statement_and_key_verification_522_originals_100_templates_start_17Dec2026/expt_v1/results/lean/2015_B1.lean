import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ∞ := 2

/-- The least possible number of distinct real zeros of `f + 6f' + 12f'' + 8f'''`, over all
three-times differentiable `f : ℝ → ℝ` with at least five distinct real zeros.
Counts use `Set.encard`, so an infinite zero set counts as `⊤`. -/
theorem statement :
    IsLeast {n : ℕ∞ | ∃ f : ℝ → ℝ,
      Differentiable ℝ f ∧ Differentiable ℝ (deriv f) ∧
      Differentiable ℝ (deriv (deriv f)) ∧
      5 ≤ {x : ℝ | f x = 0}.encard ∧
      {x : ℝ | f x + 6 * deriv f x + 12 * deriv (deriv f) x
          + 8 * deriv (deriv (deriv f)) x = 0}.encard = n} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ,
    Differentiable ℝ f ∧ Differentiable ℝ (deriv f) ∧
    Differentiable ℝ (deriv (deriv f)) ∧
    5 ≤ {x : ℝ | f x = 0}.encard := by
  refine ⟨fun _ => 0, ?_, ?_, ?_, ?_⟩
  · exact differentiable_const 0
  · simp
  · simp
  · have h : {x : ℝ | (fun _ : ℝ => (0:ℝ)) x = 0} = Set.univ := by ext; simp
    rw [h, Set.encard_eq_top_iff.mpr Set.infinite_univ]
    exact le_top

end PA
