import Mathlib
open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 4 / 3

def Admissible (p q r : ℝ → ℝ) (y : Fin 3 → ℝ → ℝ) : Prop :=
  (∀ i, Differentiable ℝ (y i) ∧
    Differentiable ℝ (deriv (y i)) ∧
    Differentiable ℝ (deriv (deriv (y i)))) ∧
  (∀ i x, deriv (deriv (deriv (y i))) x +
    p x * deriv (deriv (y i)) x + q x * deriv (y i) x +
    r x * y i x = 0) ∧
  (∀ x, (∑ i : Fin 3, (y i x) ^ 2) = 1)

noncomputable def f (y : Fin 3 → ℝ → ℝ) (x : ℝ) : ℝ :=
  ∑ i : Fin 3, (deriv (y i) x) ^ 2

def UniversalConstants (A B : ℝ) : Prop :=
  ∀ (p q r : ℝ → ℝ) (y : Fin 3 → ℝ → ℝ),
    Admissible p q r y →
    ∀ x, HasDerivAt (f y) (B * r x - A * p x * f y x) x

theorem statement :
    {s : ℝ | ∃ A B : ℝ, UniversalConstants A B ∧ s = A + B} =
      {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (p q r : ℝ → ℝ) (y : Fin 3 → ℝ → ℝ), Admissible p q r y := by
  refine ⟨fun _ => 0, fun _ => 0, fun _ => 0,
    fun i _ => if i = 0 then 1 else 0, ?_⟩
  refine ⟨?_, ?_, ?_⟩
  · intro i
    simp only [deriv_const']
    exact ⟨differentiable_const _, differentiable_const _, differentiable_const _⟩
  · intro i x
    simp
  · intro x
    simp

end PA
