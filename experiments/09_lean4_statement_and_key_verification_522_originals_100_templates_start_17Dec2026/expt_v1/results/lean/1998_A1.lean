import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := (9 * Real.sqrt 2 - 6) / 7

-- The base is z = 0 and the apex is (0,0,3).
def InCone (x y z : ℝ) : Prop :=
  0 ≤ z ∧ z ≤ 3 ∧ x ^ 2 + y ^ 2 ≤ (1 - z / 3) ^ 2

-- Rotate horizontal axes to align with the cube's edges.
-- Its horizontal center (a,b) is unrestricted.
def InscribedCube (s a b : ℝ) : Prop :=
  0 < s ∧
  (∀ u v z : ℝ, |u| ≤ s / 2 → |v| ≤ s / 2 →
    0 ≤ z → z ≤ s → InCone (a + u) (b + v) z) ∧
  (∀ u v : ℝ, (u = -s / 2 ∨ u = s / 2) →
    (v = -s / 2 ∨ v = s / 2) →
    (a + u) ^ 2 + (b + v) ^ 2 = (1 - s / 3) ^ 2)

theorem statement :
    {s : ℝ | ∃ a b : ℝ, InscribedCube s a b} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ s a b : ℝ, InscribedCube s a b := by
  let s : ℝ := (9 * Real.sqrt 2 - 6) / 7
  have ht : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg 2
  have ht2 : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs : 0 < s := by dsimp [s]; nlinarith
  have hs3 : s ≤ 3 := by dsimp [s]; nlinarith
  have hr : s ^ 2 / 2 = (1 - s / 3) ^ 2 := by
    dsimp [s]
    nlinarith
  refine ⟨s, 0, 0, hs, ?_, ?_⟩
  · intro u v z hu hv hz hzs
    have square_bound : ∀ w : ℝ, |w| ≤ s / 2 → w ^ 2 ≤ (s / 2) ^ 2 := by
      intro w hw
      rcases abs_le.mp hw with ⟨hw1, hw2⟩
      have h1 : 0 ≤ s / 2 - w := by linarith
      have h2 : 0 ≤ s / 2 + w := by linarith
      nlinarith [mul_nonneg h1 h2]
    have hu2 := square_bound u hu
    have hv2 := square_bound v hv
    have hrad : (1 - s / 3) ^ 2 ≤ (1 - z / 3) ^ 2 := by
      have h1 : 0 ≤ (1 - z / 3) - (1 - s / 3) := by linarith
      have h2 : 0 ≤ (1 - z / 3) + (1 - s / 3) := by linarith
      nlinarith [mul_nonneg h1 h2]
    refine ⟨hz, by linarith, ?_⟩
    simp only [zero_add]
    nlinarith
  · intro u v hu hv
    rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;>
      simp only [zero_add] <;> nlinarith

end PA
