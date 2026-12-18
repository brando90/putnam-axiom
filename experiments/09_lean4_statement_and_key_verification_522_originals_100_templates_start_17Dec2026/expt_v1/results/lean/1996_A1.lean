import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := (1 + Real.sqrt 2) / 2

-- Rectangle [0,w] × [0,h], with square lower-left corners (u₁,v₁), (u₂,v₂).
def Packs (x y A : ℝ) : Prop :=
  ∃ w h u₁ v₁ u₂ v₂ : ℝ,
    0 < w ∧ 0 < h ∧ w * h = A ∧
    0 ≤ u₁ ∧ 0 ≤ v₁ ∧ u₁ + x ≤ w ∧ v₁ + x ≤ h ∧
    0 ≤ u₂ ∧ 0 ≤ v₂ ∧ u₂ + y ≤ w ∧ v₂ + y ≤ h ∧
    Disjoint
      ((Set.Ioo u₁ (u₁ + x)).prod (Set.Ioo v₁ (v₁ + x)))
      ((Set.Ioo u₂ (u₂ + y)).prod (Set.Ioo v₂ (v₂ + y)))

theorem statement :
    IsLeast {A : ℝ | ∀ x y : ℝ,
      0 < x → 0 < y → x ^ 2 + y ^ 2 = 1 → Packs x y A} answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ x y : ℝ, 0 < x ∧ 0 < y ∧ x ^ 2 + y ^ 2 = 1 := by
  refine ⟨3 / 5, 4 / 5, ?_⟩
  norm_num

end PA
