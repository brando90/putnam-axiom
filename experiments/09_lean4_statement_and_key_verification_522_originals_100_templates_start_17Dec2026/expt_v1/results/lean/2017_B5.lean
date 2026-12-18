import Mathlib
open MeasureTheory

namespace PA

-- @@core
/-- A line `{x | a x₀ + b x₁ = c}` (with `(a,b) ≠ 0`) is an equalizer of the region `T`
if the two closed pieces cut by it have equal area and equal perimeter
(perimeter = 1-dimensional Hausdorff measure of the boundary). -/
def IsEqualizer (T L : Set (EuclideanSpace ℝ (Fin 2))) : Prop :=
  ∃ p q r : ℝ, (p ≠ 0 ∨ q ≠ 0) ∧
    L = {x | p * x 0 + q * x 1 = r} ∧
    volume (T ∩ {x | p * x 0 + q * x 1 ≤ r}) = volume (T ∩ {x | r ≤ p * x 0 + q * x 1}) ∧
    μH[1] (frontier (T ∩ {x | p * x 0 + q * x 1 ≤ r})) =
      μH[1] (frontier (T ∩ {x | r ≤ p * x 0 + q * x 1}))

/-- Positive integers `a > b > c` such that some (nondegenerate) triangle with side
lengths `a, b, c` has exactly two distinct equalizers. -/
def Good (a b c : ℕ) : Prop :=
  0 < c ∧ c < b ∧ b < a ∧ a < b + c ∧
    ∃ P Q R : EuclideanSpace ℝ (Fin 2),
      dist Q R = a ∧ dist R P = b ∧ dist P Q = c ∧
      Set.ncard {L | IsEqualizer (convexHull ℝ {P, Q, R}) L} = 2

noncomputable abbrev answer : ℕ := 504

theorem statement :
    (∃ a b c : ℕ, Good a b c ∧ (∀ a' b' c' : ℕ, Good a' b' c' → a ≤ a') ∧ a * b * c = answer) ∧
    (∀ a b c : ℕ, Good a b c → (∀ a' b' c' : ℕ, Good a' b' c' → a ≤ a') → a * b * c = answer) := by
  sorry

-- @@nonvac
-- `statement` has no hypotheses (it is a closed proposition), so non-vacuity is trivial.
example : True := trivial

end PA
