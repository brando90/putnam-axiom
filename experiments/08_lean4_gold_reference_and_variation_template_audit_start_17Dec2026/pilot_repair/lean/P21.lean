import Mathlib

namespace P21
noncomputable section

-- The boxed 12 occurs inside a second derivative in the solution, not a speed.
def x (t : ℝ) := t^3 - t
def y (t : ℝ) := t^4 + t
def speedSq (t : ℝ) := (deriv x t)^2 + (deriv y t)^2
def turn (t : ℝ) := deriv x t * deriv (deriv y) t - deriv y t * deriv (deriv x) t

def inflection : Prop := 0 < speedSq 0 ∧ ∃ δ : ℝ, 0 < δ ∧
  (∀ t ∈ Set.Ioo (-δ) 0, 0 < turn t) ∧ (∀ t ∈ Set.Ioo 0 δ, turn t < 0)

def Spec (a : ℝ) : Prop := inflection ∧ 0 ≤ a ∧ IsGreatest (Set.range speedSq) (a^2)
def gold : ℝ := 12
def wrong : ℝ := 13

theorem witness : speedSq 2 = 1210 := by
  have hx : HasDerivAt x (3 * (2 : ℝ)^2 * 1 - 1) 2 :=
    ((hasDerivAt_id' (2 : ℝ)).pow 3).sub (hasDerivAt_id' (2 : ℝ))
  have hy : HasDerivAt y (4 * (2 : ℝ)^3 * 1 + 1) 2 :=
    ((hasDerivAt_id' (2 : ℝ)).pow 4).add (hasDerivAt_id' (2 : ℝ))
  unfold speedSq
  rw [hx.deriv, hy.deriv]
  norm_num

theorem rejects (a : ℝ) (h : a^2 < 1210) : ¬ Spec a := by
  intro ha
  exact (not_le_of_gt h) (ha.2.2.2 (show 1210 ∈ Set.range speedSq from ⟨2, witness⟩))

theorem refutes : ¬ Spec gold := rejects gold (by norm_num [gold])
theorem negative : ¬ Spec wrong := rejects wrong (by norm_num [wrong])

end
end P21
