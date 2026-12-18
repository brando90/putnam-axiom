import Mathlib

open Real

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 480 / 49

theorem statement :
    IsGreatest
      {s : ℝ | ∃ x : Fin 10 → ℝ,
        (∑ i : Fin 10, Real.cos (x i)) = 0 ∧
        s = ∑ i : Fin 10, Real.cos (3 * x i)}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ x : Fin 10 → ℝ, (∑ i : Fin 10, Real.cos (x i)) = 0 :=
  ⟨fun _ => Real.pi / 2, by simp [Real.cos_pi_div_two]⟩

end PA
