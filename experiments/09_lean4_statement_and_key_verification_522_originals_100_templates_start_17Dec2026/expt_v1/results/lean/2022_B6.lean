import Mathlib

open Set

namespace PA

-- @@core
def IsSolution (f : ℝ → ℝ) : Prop :=
  ContinuousOn f (Ioi 0) ∧
  (∀ x : ℝ, 0 < x → 0 < f x) ∧
  ∀ x y : ℝ, 0 < x → 0 < y →
    f (x * f y) + f (y * f x) = 1 + f (x + y)

def NormalizedForm (f : ℝ → ℝ) (a b c d : ℝ) : Prop :=
  d = 1 ∧ ∀ x : ℝ, 0 < x →
    c * x + d ≠ 0 ∧ f x = (a * x + b) / (c * x + d)

noncomputable abbrev answer : ℝ := 2

theorem statement :
    (∀ f : ℝ → ℝ, IsSolution f ↔
      ∃ t : ℝ, 0 ≤ t ∧ ∀ x : ℝ, 0 < x → f x = 1 / (1 + t * x)) ∧
    {s : ℝ | ∃ (f : ℝ → ℝ) (a b c d : ℝ),
      IsSolution f ∧ NormalizedForm f a b c d ∧ s = b + d} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (f : ℝ → ℝ) (a b c d : ℝ),
      IsSolution f ∧ NormalizedForm f a b c d := by
  refine ⟨(fun _ => 1), 0, 1, 0, 1, ?_, ?_⟩
  · exact ⟨continuousOn_const, fun _ _ => zero_lt_one, fun _ _ _ _ => rfl⟩
  · norm_num [NormalizedForm]

end PA
