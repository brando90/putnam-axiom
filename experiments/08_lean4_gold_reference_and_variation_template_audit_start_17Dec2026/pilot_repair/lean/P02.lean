import Mathlib
namespace P02
-- The multiplier y in set 1 is a scalar, separate from the ordinate.
noncomputable def curve (x : ℝ) := x^3
def Meets (a b : ℝ) := b ≠ a ∧ curve b = curve a + deriv curve a * (b-a)
def Ratio (a b r : ℝ) := deriv curve b = r * deriv curve a
def Spec (r : ℝ) := ∀ a b, Meets a b → ∀ t, Ratio a b t ↔ t = r
def gold : ℝ := 4
theorem slope (a : ℝ) : deriv curve a = 3*a^2 := by
  change deriv (fun x : ℝ => x^3) a = _
  simpa only [Nat.cast_ofNat] using (hasDerivAt_pow 3 a).deriv
theorem witness : Meets 1 (-2) := by
  unfold Meets
  rw [slope]
  norm_num [curve]
theorem solves : Spec gold := by
  rintro a b ⟨ne,h⟩ t
  rw [slope] at h
  unfold curve at h
  have hf : (b-a)^2*(b+2*a)=0 := by linarith
  have hb := (mul_eq_zero.mp hf).resolve_left (pow_ne_zero 2 (sub_ne_zero.mpr ne))
  have ha : a ≠ 0 := by intro hz; apply ne; linarith
  unfold Ratio gold
  rw [slope, slope, show b = -2*a by linarith]
  constructor
  · intro eq
    apply mul_right_cancel₀ (show (3:ℝ)*a^2 ≠ 0 by positivity)
    linarith
  · rintro rfl; ring
theorem negative : ¬ Spec 2 := by
  intro h
  exact (by norm_num [gold] : gold ≠ 2) ((h _ _ witness gold).mp ((solves _ _ witness gold).mpr rfl))
end P02
