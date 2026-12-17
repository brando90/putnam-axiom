import Mathlib

namespace P22
noncomputable section

-- The prompt says "closed interval (0,1)" but samples f(1). State both readings.
def error (f : ℝ → ℝ) (n : ℕ) :=
  |(∫ x in (0 : ℝ)..1, f x) - (1 / (n : ℝ)) * ∑ k ∈ Finset.Icc 1 n, f ((k : ℝ) / n)|

def admissible (closed : Bool) (f : ℝ → ℝ) (M : ℝ) :=
  (closed = true → ContinuousOn f (Set.Icc 0 1)) ∧
  ∀ x ∈ Set.Ioo (0 : ℝ) 1, DifferentiableAt ℝ f x ∧ |deriv f x| ≤ M

def Spec (closed : Bool) (a : ℝ → ℕ → ℝ) : Prop :=
  ∀ (M : ℝ) (n : ℕ), 0 ≤ M → 0 < n → ∀ f, admissible closed f M → error f n ≤ a M n

def gold (M : ℝ) (n : ℕ) := M / n
def wrong (M : ℝ) (n : ℕ) := M / (3 * n)

theorem witness (closed : Bool) : admissible closed (fun x => x) 1 := by
  refine ⟨fun _ => continuous_id.continuousOn, ?_⟩
  intro x _
  exact ⟨differentiableAt_id, by simp⟩

theorem negative (closed : Bool) : ¬ Spec closed wrong := by
  intro h
  have h' := h 1 1 (by norm_num) (by decide) _ (witness closed)
  norm_num [wrong, error, integral_id, Finset.Icc_self, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)] at h'

end
end P22
