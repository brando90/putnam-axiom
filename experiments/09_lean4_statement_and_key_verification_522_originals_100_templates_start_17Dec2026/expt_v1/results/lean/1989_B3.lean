import Mathlib

open Set MeasureTheory
open scoped BigOperators

namespace PA

-- @@core
noncomputable def moment (f : ℝ → ℝ) (n : ℕ) : ℝ :=
  ∫ x in Ici (0 : ℝ), x ^ n * f x

noncomputable abbrev answer (mu0 : ℝ) (n : ℕ) : ℝ :=
  (n.factorial : ℝ) * mu0 /
    ((3 : ℝ) ^ n * ∏ m ∈ Finset.Icc 1 n, (1 - 1 / (2 : ℝ) ^ m))

theorem statement (f : ℝ → ℝ)
    (hdiff : DifferentiableOn ℝ f (Ici 0))
    (hode : ∀ x : ℝ, 0 < x → deriv f x = -3 * f x + 6 * f (2 * x))
    (hbound : ∀ x : ℝ, 0 ≤ x → |f x| ≤ Real.exp (-Real.sqrt x)) :
    ∀ n : ℕ, IntegrableOn (fun x : ℝ => x ^ n * f x) (Ici 0) ∧
      moment f n = answer (moment f 0) n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ,
    DifferentiableOn ℝ f (Ici 0) ∧
    (∀ x : ℝ, 0 < x → deriv f x = -3 * f x + 6 * f (2 * x)) ∧
    (∀ x : ℝ, 0 ≤ x → |f x| ≤ Real.exp (-Real.sqrt x)) := by
  refine ⟨fun _ => 0, differentiableOn_const 0, ?_, ?_⟩
  · intro x hx
    simp
  · intro x hx
    simpa using (le_of_lt (Real.exp_pos (-Real.sqrt x)))

end PA
