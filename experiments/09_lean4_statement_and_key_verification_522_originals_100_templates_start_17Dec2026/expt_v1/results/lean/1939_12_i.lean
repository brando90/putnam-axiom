import Mathlib

open Real

namespace PA

-- @@core
noncomputable abbrev answer : (ℝ → ℝ) → ℝ → ℝ :=
  fun f a => (⌊a ^ 2⌋ : ℝ) * f a -
    ∑ k ∈ Finset.Icc 1 (⌊a ^ 2⌋.toNat), f (Real.sqrt (k : ℝ))

theorem statement :
    ∀ f : ℝ → ℝ, ContDiff ℝ 1 f → ∀ a : ℝ, 1 < a →
      ((∫ x in (1 : ℝ)..a, (⌊x⌋ : ℝ) * deriv f x) =
          (⌊a⌋ : ℝ) * f a - ∑ k ∈ Finset.Icc 1 (⌊a⌋.toNat), f (k : ℝ)) ∧
      ((∫ x in (1 : ℝ)..a, (⌊x ^ 2⌋ : ℝ) * deriv f x) = answer f a) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (f : ℝ → ℝ) (a : ℝ), ContDiff ℝ 1 f ∧ 1 < a :=
  ⟨fun _ => 0, 2, contDiff_const, by norm_num⟩

end PA
