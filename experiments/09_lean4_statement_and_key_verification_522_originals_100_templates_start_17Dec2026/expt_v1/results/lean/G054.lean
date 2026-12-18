import Mathlib

open Real

namespace PA

-- @@core
/-- Coefficient of `x^n` in the power series of `(1 + x)^α` about `x = 0`, i.e. the `n`-th
Taylor coefficient at `0` of the real function `x ↦ (1 + x)^α` (which is real-analytic on
`|x| < 1`, so its power-series coefficients are exactly its Taylor coefficients). -/
noncomputable def C (n : ℕ) (α : ℝ) : ℝ :=
  iteratedDeriv n (fun x : ℝ => (1 + x) ^ α) 0 / (n.factorial : ℝ)

/-- The generator doubles `c`: the problem uses `n = 2c`. -/
def Dom (c : ℕ) : Prop := 1 ≤ c ∧ c ≤ 10000

noncomputable abbrev answer (c : ℕ) : ℝ := ((2 * c : ℕ) : ℝ)

theorem statement (c : ℕ) (h : Dom c) :
    (∫ y in (0:ℝ)..1,
        C (2 * c) (-y - 1) * ∑ k ∈ Finset.Icc 1 (2 * c), (1 : ℝ) / (y + (k : ℝ)))
      = answer c := by sorry

-- @@inst_R1
example := statement 9708 (by unfold Dom; norm_num)
-- @@key_R1
example : answer 9708 = 19416 := by norm_num
-- @@inst_R2
example := statement 4023 (by unfold Dom; norm_num)
-- @@key_R2
example : answer 4023 = 8046 := by norm_num
-- @@inst_R3
example := statement 7386 (by unfold Dom; norm_num)
-- @@key_R3
example : answer 7386 = 14772 := by norm_num
-- @@inst_R4
example := statement 7614 (by unfold Dom; norm_num)
-- @@key_R4
example : answer 7614 = 15228 := by norm_num
-- @@inst_R5
example := statement 6210 (by unfold Dom; norm_num)
-- @@key_R5
example : answer 6210 = 12420 := by norm_num
-- @@inst_D1
example := statement 3718 (by unfold Dom; norm_num)
-- @@key_D1
example : answer 3718 = 7436 := by norm_num
-- @@inst_D2
example := statement 1881 (by unfold Dom; norm_num)
-- @@key_D2
example : answer 1881 = 3762 := by norm_num
-- @@inst_D3
example := statement 3305 (by unfold Dom; norm_num)
-- @@key_D3
example : answer 3305 = 6610 := by norm_num
-- @@inst_D4
example := statement 5486 (by unfold Dom; norm_num)
-- @@key_D4
example : answer 5486 = 10972 := by norm_num
-- @@inst_D5
example := statement 1796 (by unfold Dom; norm_num)
-- @@key_D5
example : answer 1796 = 3592 := by norm_num
-- @@inst_D6
example := statement 9136 (by unfold Dom; norm_num)
-- @@key_D6
example : answer 9136 = 18272 := by norm_num
-- @@inst_D7
example := statement 1 (by unfold Dom; norm_num)
-- @@key_D7
example : answer 1 = 2 := by norm_num
-- @@inst_D8
example := statement 10000 (by unfold Dom; norm_num)
-- @@key_D8
example : answer 10000 = 20000 := by norm_num

-- @@nonvac
theorem nonvacuity : ∃ c : ℕ, Dom c := ⟨1, by unfold Dom; norm_num⟩

end PA
