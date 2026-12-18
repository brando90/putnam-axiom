import Mathlib
open Filter Topology

namespace PA

-- @@core
/-- The mean `s_n = (α₁ + ⋯ + α_n)/n`, with `α₁` stored as `α 0` and `n = k + 1`. -/
noncomputable def s (α : ℕ → ℝ) (k : ℕ) : ℝ :=
  (∑ i ∈ Finset.range (k + 1), α i) / ((k : ℝ) + 1)

/-- The mean `r_n = (α₁⁻¹ + ⋯ + α_n⁻¹)/n`, with `n = k + 1`. -/
noncomputable def r (α : ℕ → ℝ) (k : ℕ) : ℝ :=
  (∑ i ∈ Finset.range (k + 1), (α i)⁻¹) / ((k : ℝ) + 1)

noncomputable abbrev answer : ℝ := 1

/-- The greatest lower bound of `(lim s_n)(lim r_n)` over all positive sequences for
which both limits exist is `answer`, and it is attained. -/
theorem statement :
    IsLeast {p : ℝ | ∃ α : ℕ → ℝ, (∀ i, 0 < α i) ∧ ∃ S R : ℝ,
      Tendsto (s α) atTop (𝓝 S) ∧ Tendsto (r α) atTop (𝓝 R) ∧ p = S * R} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ α : ℕ → ℝ, (∀ i, 0 < α i) ∧ ∃ S R : ℝ,
    Tendsto (s α) atTop (𝓝 S) ∧ Tendsto (r α) atTop (𝓝 R) := by
  have h : ∀ k : ℕ, ((k : ℝ) + 1) / ((k : ℝ) + 1) = 1 := fun k => by
    have : (k : ℝ) + 1 ≠ 0 := by positivity
    field_simp
  refine ⟨fun _ => 1, fun _ => one_pos, 1, 1, ?_, ?_⟩
  · have : s (fun _ => (1:ℝ)) = fun _ => 1 := by
      funext k; simp [s, h]
    rw [this]; exact tendsto_const_nhds
  · have : r (fun _ => (1:ℝ)) = fun _ => 1 := by
      funext k; simp [r, h]
    rw [this]; exact tendsto_const_nhds

end PA
