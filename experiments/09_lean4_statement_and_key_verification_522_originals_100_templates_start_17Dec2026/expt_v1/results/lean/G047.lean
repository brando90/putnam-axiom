import Mathlib
open Real

namespace PA

-- @@core
/-- f 0 = exp, f (n+1) x = x * f_n'(x).  This is the recurrence of the original problem and of the
released rows R1-R5.  The generator's `functional_q` has a typo: it prints `f_n(x) = x f'_n(x)`
for D1-D6 and D8. Read literally, that text is ill-posed. This file formalizes the intended
recurrence, the one the generator's own solution text solves. -/
noncomputable def f : ℕ → ℝ → ℝ
  | 0 => Real.exp
  | n + 1 => fun x => x * deriv (f n) x

def Dom (p : ℕ) : Prop := 1 ≤ p ∧ p ≤ 1000

noncomputable abbrev answer (p : ℕ) : ℝ := Real.exp ((p : ℝ) * Real.exp 1)

theorem statement (p : ℕ) (h : Dom p) :
    HasSum (fun n : ℕ => f n (p : ℝ) / (n.factorial : ℝ)) (answer p) := by sorry

-- @@inst_R1
example := statement 852 (by norm_num [Dom])
-- @@key_R1
example : answer 852 = Real.exp 1 ^ ((852 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_R2
example := statement 432 (by norm_num [Dom])
-- @@key_R2
example : answer 432 = Real.exp 1 ^ ((432 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_R3
example := statement 259 (by norm_num [Dom])
-- @@key_R3
example : answer 259 = Real.exp 1 ^ ((259 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_R4
example := statement 855 (by norm_num [Dom])
-- @@key_R4
example : answer 855 = Real.exp 1 ^ ((855 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_R5
example := statement 84 (by norm_num [Dom])
-- @@key_R5
example : answer 84 = Real.exp 1 ^ ((84 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_D1
example := statement 550 (by norm_num [Dom])
-- @@key_D1
example : answer 550 = Real.exp 1 ^ ((550 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_D2
example := statement 888 (by norm_num [Dom])
-- @@key_D2
example : answer 888 = Real.exp 1 ^ ((888 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_D3
example := statement 544 (by norm_num [Dom])
-- @@key_D3
example : answer 544 = Real.exp 1 ^ ((544 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_D4
example := statement 76 (by norm_num [Dom])
-- @@key_D4
example : answer 76 = Real.exp 1 ^ ((76 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_D5
example := statement 421 (by norm_num [Dom])
-- @@key_D5
example : answer 421 = Real.exp 1 ^ ((421 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_D6
example := statement 279 (by norm_num [Dom])
-- @@key_D6
example : answer 279 = Real.exp 1 ^ ((279 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@inst_D8
example := statement 1000 (by norm_num [Dom])
-- @@key_D8
example : answer 1000 = Real.exp 1 ^ ((1000 : ℝ) * Real.exp 1) := by
  simp [answer, Real.exp_one_rpow]

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, Dom p := ⟨1, by norm_num [Dom]⟩

end PA
