import Mathlib

open scoped BigOperators

namespace PA

-- @@core
/-- `p n = P(X = n)`: a probability distribution on ℕ with E[X]=1, E[X^2]=2, E[X^3]=5. -/
def Feasible (p : ℕ → ℝ) : Prop :=
  (∀ n, 0 ≤ p n) ∧ HasSum p 1 ∧
  HasSum (fun n : ℕ => (n : ℝ) * p n) 1 ∧
  HasSum (fun n : ℕ => (n : ℝ) ^ 2 * p n) 2 ∧
  HasSum (fun n : ℕ => (n : ℝ) ^ 3 * p n) 5

/-- `p` minimizes `P(X = 0)` among feasible distributions. -/
def Minimizer (p : ℕ → ℝ) : Prop :=
  Feasible p ∧ ∀ q, Feasible q → p 0 ≤ q 0

noncomputable abbrev answer (x : ℕ) : ℝ :=
  if x = 0 then 1 / 3 else if x = 1 then 1 / 2 else if x = 3 then 1 / 6 else 0

def Dom (x : ℕ) : Prop := x ≤ 100000

theorem statement (x : ℕ) (h : Dom x) :
    (∃ p, Minimizer p) ∧ ∀ p, Minimizer p → p x = answer x := by sorry

-- @@inst_R1
example := statement 75529 (by norm_num [Dom])
-- @@key_R1
example : answer 75529 = (0 : ℝ) := by norm_num [answer]

-- @@inst_R2
example := statement 99125 (by norm_num [Dom])
-- @@key_R2
example : answer 99125 = (0 : ℝ) := by norm_num [answer]

-- @@inst_R3
example := statement 61669 (by norm_num [Dom])
-- @@key_R3
example : answer 61669 = (0 : ℝ) := by norm_num [answer]

-- @@inst_R4
example := statement 85394 (by norm_num [Dom])
-- @@key_R4
example : answer 85394 = (0 : ℝ) := by norm_num [answer]

-- @@inst_R5
example := statement 36458 (by norm_num [Dom])
-- @@key_R5
example : answer 36458 = (0 : ℝ) := by norm_num [answer]

-- @@inst_D1
example := statement 18332 (by norm_num [Dom])
-- @@key_D1
example : answer 18332 = (0 : ℝ) := by norm_num [answer]

-- @@inst_D2
example := statement 71781 (by norm_num [Dom])
-- @@key_D2
example : answer 71781 = (0 : ℝ) := by norm_num [answer]

-- @@inst_D3
example := statement 59590 (by norm_num [Dom])
-- @@key_D3
example : answer 59590 = (0 : ℝ) := by norm_num [answer]

-- @@inst_D4
example := statement 23632 (by norm_num [Dom])
-- @@key_D4
example : answer 23632 = (0 : ℝ) := by norm_num [answer]

-- @@inst_D5
example := statement 25156 (by norm_num [Dom])
-- @@key_D5
example : answer 25156 = (0 : ℝ) := by norm_num [answer]

-- @@inst_D6
example := statement 16216 (by norm_num [Dom])
-- @@key_D6
example : answer 16216 = (0 : ℝ) := by norm_num [answer]

-- @@inst_D7
example := statement 0 (by norm_num [Dom])
-- @@key_D7
-- stored key is the Python float 0.3333333333333333, i.e. the rendering of 1/3
example : answer 0 = (1 / 3 : ℝ) := by norm_num [answer]

-- @@inst_D8
example := statement 100000 (by norm_num [Dom])
-- @@key_D8
example : answer 100000 = (0 : ℝ) := by norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ x : ℕ, Dom x := ⟨0, by norm_num [Dom]⟩

/-- Extra sanity check: the feasible set is nonempty (witness 1/3, 1/2, 0, 1/6). -/
example : Feasible (fun n => if n = 0 then 1/3 else if n = 1 then 1/2 else if n = 3 then 1/6 else 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro n; dsimp only; split_ifs <;> norm_num
  all_goals
    first
    | (convert hasSum_sum_of_ne_finset_zero (s := Finset.range 4) ?_ using 1
       · simp [Finset.sum_range_succ]; norm_num
       · intro n hn; simp at hn
         have h0 : n ≠ 0 := by omega
         have h1 : n ≠ 1 := by omega
         have h3 : n ≠ 3 := by omega
         simp [h0, h1, h3])

end PA
