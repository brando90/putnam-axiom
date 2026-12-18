import Mathlib

namespace PA

-- @@core
/-- The reference third-order linear operator:
z''' + 3P z'' + (2P^2 + P' + 4Q) z' + (4PQ + 2Q') z. -/
noncomputable abbrev answer : (ℝ → ℝ) → (ℝ → ℝ) → (ℝ → ℝ) → ℝ → ℝ :=
  fun P Q z x =>
    deriv (deriv (deriv z)) x + 3 * P x * deriv (deriv z) x
      + (2 * P x ^ 2 + deriv P x + 4 * Q x) * deriv z x
      + (4 * P x * Q x + 2 * deriv Q x) * z x

/-- `y` is a (twice differentiable) integral of `y'' + P y' + Q y = 0` on ℝ. -/
def IsSol (P Q y : ℝ → ℝ) : Prop :=
  Differentiable ℝ y ∧ Differentiable ℝ (deriv y) ∧
    ∀ x, deriv (deriv y) x + P x * deriv y x + Q x * y x = 0

theorem statement (P Q : ℝ → ℝ) (hP : Differentiable ℝ P) (hQ : Differentiable ℝ Q)
    (u v : ℝ → ℝ) (hu : IsSol P Q u) (hv : IsSol P Q v)
    (hind : LinearIndependent ℝ ![u, v]) :
    ∀ x, answer P Q (fun t => u t * v t) x = 0 := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (P Q : ℝ → ℝ) (u v : ℝ → ℝ),
    Differentiable ℝ P ∧ Differentiable ℝ Q ∧ IsSol P Q u ∧ IsSol P Q v ∧
      LinearIndependent ℝ ![u, v] := by
  refine ⟨fun _ => 0, fun _ => 0, fun _ => 1, fun t => t, differentiable_const _,
    differentiable_const _, ?_, ?_, ?_⟩
  · refine ⟨differentiable_const _, ?_, ?_⟩
    · simp
    · intro x; simp
  · refine ⟨differentiable_id, ?_, ?_⟩
    · have : deriv (fun t : ℝ => t) = fun _ => 1 := by funext x; simp
      rw [this]; exact differentiable_const _
    · intro x
      have : deriv (fun t : ℝ => t) = fun _ => 1 := by funext x; simp
      simp [this]
  · rw [LinearIndependent.pair_iff]
    intro s t h
    have h0 := congrFun h 0
    have h1 := congrFun h 1
    simp at h0 h1
    exact ⟨h0, by simpa [h0] using h1⟩

end PA
