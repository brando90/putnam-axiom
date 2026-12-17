import Mathlib

namespace P32
noncomputable section

-- Require a defined real-valued expression on the whole stated domain.
-- None denotes a log with nonpositive argument, even though Lean totalizes log.
def Spec (aSum : ℝ → Option ℝ) : Prop :=
  ∀ a : ℝ, 0 < |a| → |a| < 1 →
    ∃ lo hi : ℝ, lo < hi ∧ aSum a = some (lo + hi) ∧
      ∀ b : ℝ, (∃! x : ℝ, a*x+b = Real.log (1+x^2)) ↔ b < lo ∨ hi < b

def gold (a : ℝ) : Option ℝ :=
  if 0 < 2 - 2/a then some (2 * Real.log (2 - 2/a) - 2) else none

def wrong (a : ℝ) : Option ℝ :=
  if 0 < 2 + 2/a then some (2 * Real.log (2 + 2/a) - 2) else none

theorem witness : 0 < |(1/2 : ℝ)| ∧ |(1/2 : ℝ)| < 1 ∧ gold (1/2) = none := by
  norm_num [gold, abs_of_pos (by norm_num : (0 : ℝ) < 1/2)]

theorem refutes : ¬ Spec gold := by
  intro h
  obtain ⟨_, _, _, he, _⟩ := h (1/2) witness.1 witness.2.1
  rw [witness.2.2] at he
  contradiction

theorem negative : ¬ Spec wrong := by
  intro h
  have heq : |(-1 : ℝ)/2| = 1/2 := by rw [abs_div]; norm_num
  obtain ⟨_, _, _, he, _⟩ := h (-1/2) (by rw [heq]; norm_num) (by rw [heq]; norm_num)
  norm_num [wrong] at he
  contradiction

end
end P32
