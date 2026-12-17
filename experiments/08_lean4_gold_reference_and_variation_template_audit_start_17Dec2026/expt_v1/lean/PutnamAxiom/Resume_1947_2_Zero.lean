import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace PutnamAxiom.Resume_1947_2_Zero

noncomputable def gold (f : ℝ → ℝ) (x : ℝ) : ℝ := (f 1) ^ (x ^ 2)
def ProblemHyp (f : ℝ → ℝ) : Prop :=
  Continuous f ∧ ∀ x y : ℝ, f (Real.sqrt (x ^ 2 + y ^ 2)) = f x * f y

def zeroFn : ℝ → ℝ := fun _ => 0

theorem witness : ProblemHyp zeroFn := by
  constructor
  · exact continuous_const
  · intro x y
    simp [zeroFn]

theorem zero_value : zeroFn 0 = 0 := rfl

theorem neg_control : zeroFn 0 ≠ gold zeroFn 0 := by
  norm_num [zeroFn, gold]

theorem refutes_unqualified_gold :
    ¬ (∀ f : ℝ → ℝ, ProblemHyp f → ∀ x : ℝ, f x = gold f x) := by
  intro h
  exact neg_control (h zeroFn witness 0)

end PutnamAxiom.Resume_1947_2_Zero
