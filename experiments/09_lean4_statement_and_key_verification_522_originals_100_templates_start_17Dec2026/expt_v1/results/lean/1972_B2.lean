import Mathlib
open Set

namespace PA
-- @@core
noncomputable abbrev answer (s₀ v₀ : ℝ) : ℝ := 2 * s₀ / v₀

def Admissible (s₀ v₀ T : ℝ) : Prop :=
  0 < T ∧ ∃ v a : ℝ → ℝ,
    ContinuousOn v (Icc 0 T) ∧
    (∀ t ∈ Ioo 0 T, HasDerivAt v (a t) t) ∧
    AntitoneOn a (Ioo 0 T) ∧
    v 0 = 0 ∧ v T = v₀ ∧
    (∫ t in 0..T, |v t|) = s₀

theorem statement (s₀ v₀ : ℝ) (hs : 0 < s₀) (hv : 0 < v₀) :
    IsGreatest {T : ℝ | Admissible s₀ v₀ T} (answer s₀ v₀) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ s₀ v₀ : ℝ,
    0 < s₀ ∧ 0 < v₀ ∧ Admissible s₀ v₀ 1 := by
  refine ⟨1 / 2, 1, by norm_num, by norm_num, by norm_num, id,
    (fun _ => 1), continuous_id.continuousOn, ?_, ?_, rfl, rfl, ?_⟩
  · intro t ht
    exact hasDerivAt_id t
  · intro x hx y hy hxy
    exact le_rfl
  · calc
      (∫ t in (0 : ℝ)..1, |id t|) = ∫ t in (0 : ℝ)..1, t := by
        apply intervalIntegral.integral_congr
        intro t ht
        simp only [Set.uIcc_of_le (by norm_num : (0 : ℝ) ≤ 1)] at ht
        exact abs_of_nonneg ht.1
      _ = 1 / 2 := by norm_num

end PA
