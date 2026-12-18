import Mathlib

open Set Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ := fun x => Real.sqrt (1 - x ^ 2)

def Admissible (f : ℝ → ℝ) : Prop :=
  ContinuousOn f (Icc (-1) 1) ∧
  (∀ x ∈ Icc (-1 : ℝ) 1,
    f x = ((2 - x ^ 2) / 2) * f (x ^ 2 / (2 - x ^ 2))) ∧
  f 0 = 1 ∧
  ∃ L : ℝ, Tendsto (fun x => f x / Real.sqrt (1 - x))
    (nhdsWithin 1 (Iio 1)) (𝓝 L)

theorem statement (f : ℝ → ℝ) :
    Admissible f ↔ EqOn f answer (Icc (-1) 1) := by
  sorry

-- @@nonvac
set_option maxHeartbeats 800000 in
theorem nonvacuity : ∃ f : ℝ → ℝ, Admissible f := by
  refine ⟨fun x => Real.sqrt (1 - x ^ 2), ?_, ?_, ?_, ?_⟩
  · exact (Real.continuous_sqrt.comp
      (continuous_const.sub (continuous_id.pow 2))).continuousOn
  · intro x hx
    dsimp only
    have hx2 : x ^ 2 ≤ 1 := by nlinarith [hx.1, hx.2]
    have hd : 0 < 2 - x ^ 2 := by linarith
    have he : 1 - (x ^ 2 / (2 - x ^ 2)) ^ 2 =
        (2 / (2 - x ^ 2)) ^ 2 * (1 - x ^ 2) := by
      field_simp
      <;> ring
    rw [he, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq_eq_abs,
      abs_of_pos (div_pos (by norm_num) hd)]
    field_simp
    <;> ring
  · norm_num
  · refine ⟨Real.sqrt 2, ?_⟩
    have hlim : Tendsto (fun x : ℝ => Real.sqrt (1 + x))
        (nhdsWithin 1 (Iio 1)) (𝓝 (Real.sqrt 2)) := by
      have h : Continuous (fun x : ℝ => Real.sqrt (1 + x)) :=
        Real.continuous_sqrt.comp (continuous_const.add continuous_id)
      have h' : Tendsto (fun x : ℝ => Real.sqrt (1 + x))
          (𝓝 (1 : ℝ)) (𝓝 (Real.sqrt (1 + (1 : ℝ)))) :=
        h.continuousAt
      simpa only [one_add_one_eq_two] using
        h'.mono_left nhdsWithin_le_nhds
    apply hlim.congr'
    filter_upwards [self_mem_nhdsWithin] with x hx
    have hx1 : 0 < 1 - x := sub_pos.mpr hx
    rw [← Real.sqrt_div' _ (le_of_lt hx1)]
    congr 1
    symm
    apply (div_eq_iff (ne_of_gt hx1)).2
    ring

end PA
