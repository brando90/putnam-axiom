import Mathlib

namespace PA

-- @@core
abbrev Dom : Prop := True

noncomputable abbrev answer (v₀ s₀ : ℝ) : ℝ := 2 * s₀ / v₀

def TraverseTimes (v₀ s₀ : ℝ) : Set ℝ :=
  {T : ℝ | 0 ≤ T ∧ ∃ (x v a : ℝ → ℝ),
    (∀ t ∈ Set.Icc 0 T, HasDerivAt x (v t) t) ∧
    (∀ t ∈ Set.Icc 0 T, HasDerivAt v (a t) t) ∧
    AntitoneOn a (Set.Icc 0 T) ∧
    v 0 = 0 ∧
    v T = v₀ ∧
    (∫ t in (0 : ℝ)..T, |v t|) = s₀}

theorem statement (h : Dom) (v₀ s₀ : ℝ) (hv₀ : 0 < v₀) (hs₀ : 0 < s₀) :
    IsGreatest (TraverseTimes v₀ s₀) (answer v₀ s₀) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (v₀ s₀ : ℝ), Dom ∧ 0 < v₀ ∧ 0 < s₀ :=
  ⟨1, 1, trivial, by norm_num, by norm_num⟩

end PA
