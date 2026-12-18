import Mathlib
open MeasureTheory Set

namespace PA

-- @@core
/-- Median of three reals. -/
noncomputable def med3 (a b c : ℝ) : ℝ := max (min a b) (min (max a b) c)

/-- One trim: split a list of `3m` numbers into `m` groups of 3 consecutive entries
and keep the median of each group. -/
noncomputable def trim (m : ℕ) (v : Fin (m * 3) → ℝ) : Fin m → ℝ := fun i =>
  med3 (v ⟨3 * i.val, by omega⟩) (v ⟨3 * i.val + 1, by omega⟩) (v ⟨3 * i.val + 2, by omega⟩)

/-- The number left after repeatedly trimming a list of `3^n` numbers. -/
noncomputable def survivor : (n : ℕ) → (Fin (3 ^ n) → ℝ) → ℝ
  | 0, v => v ⟨0, by simp⟩
  | n + 1, v => survivor n (trim (3 ^ n) (fun j => v (Fin.cast (pow_succ 3 n).symm j)))

/-- Joint law of `3^n` i.i.d. Uniform[0,1] numbers. -/
noncomputable def unifPi (n : ℕ) : Measure (Fin (3 ^ n) → ℝ) :=
  Measure.pi fun _ => volume.restrict (Icc (0:ℝ) 1)

/-- `μ_n = E|X_n - 1/2|`, with `X_n` the survivor of trimming `3^n` i.i.d. U[0,1] numbers. -/
noncomputable def mu (n : ℕ) : ℝ := ∫ v, |survivor n v - 1/2| ∂(unifPi n)

/-- Generator's key: `(1/4)(2/3)^c`. -/
noncomputable def answer (c : ℕ) : ℝ := (1/4 : ℝ) * (2/3 : ℝ) ^ c

/-- Generator range of `c_2021`. -/
def Dom (c : ℕ) : Prop := c ≤ 100000

/-- Generator question (D draws): "smallest possible value of μ", μ = E|X - 1/2| for X
obtained from `3^c` numbers with consecutive triplets. μ is a determined number, so the
question asks for μ itself. (FALSE for c ≥ 1: μ_1 = 3/16 ≠ 1/6.) -/
theorem statement (c : ℕ) (h : Dom c) : mu c = answer c := by sorry

/-- The released rows R1–R5 instead ask the ORIGINAL question: the largest `C` with
`μ_n ≥ C (2/3)^n` for all `0 ≤ n ≤ c`. -/
noncomputable def answer_orig (_c : ℕ) : ℝ := 1/4

def OrigClaim (c : ℕ) : Prop :=
    IsGreatest {C : ℝ | ∀ n : ℕ, n ≤ c → C * (2/3 : ℝ) ^ n ≤ mu n} (answer_orig c)

-- @@inst_R1
-- R rows ask the original question; they do not instantiate the template `statement`.
-- We check only that c is in the domain and that `OrigClaim` specializes (as a Prop).
example : Dom 52184 := by unfold Dom; norm_num
noncomputable example : Prop := OrigClaim 52184
-- @@key_R1
example : answer_orig 52184 = 1/4 := by norm_num [answer_orig]
-- @@inst_R2
example : Dom 16011 := by unfold Dom; norm_num
noncomputable example : Prop := OrigClaim 16011
-- @@key_R2
example : answer_orig 16011 = 1/4 := by norm_num [answer_orig]
-- @@inst_R3
example : Dom 86870 := by unfold Dom; norm_num
noncomputable example : Prop := OrigClaim 86870
-- @@key_R3
example : answer_orig 86870 = 1/4 := by norm_num [answer_orig]
-- @@inst_R4
example : Dom 83819 := by unfold Dom; norm_num
noncomputable example : Prop := OrigClaim 83819
-- @@key_R4
example : answer_orig 83819 = 1/4 := by norm_num [answer_orig]
-- @@inst_R5
example : Dom 6629 := by unfold Dom; norm_num
noncomputable example : Prop := OrigClaim 6629
-- @@key_R5
example : answer_orig 6629 = 1/4 := by norm_num [answer_orig]
-- @@inst_D1
example := statement 50164 (by unfold Dom; norm_num)
-- @@key_D1
example : answer 50164 = (1/4 : ℝ) * (2/3 : ℝ) ^ 50164 := by rfl
-- @@inst_D2
example := statement 57837 (by unfold Dom; norm_num)
-- @@key_D2
example : answer 57837 = (1/4 : ℝ) * (2/3 : ℝ) ^ 57837 := by rfl
-- @@inst_D3
example := statement 14927 (by unfold Dom; norm_num)
-- @@key_D3
example : answer 14927 = (1/4 : ℝ) * (2/3 : ℝ) ^ 14927 := by rfl
-- @@inst_D4
example := statement 6703 (by unfold Dom; norm_num)
-- @@key_D4
example : answer 6703 = (1/4 : ℝ) * (2/3 : ℝ) ^ 6703 := by rfl
-- @@inst_D5
example := statement 25065 (by unfold Dom; norm_num)
-- @@key_D5
example : answer 25065 = (1/4 : ℝ) * (2/3 : ℝ) ^ 25065 := by rfl
-- @@inst_D6
example := statement 6668 (by unfold Dom; norm_num)
-- @@key_D6
example : answer 6668 = (1/4 : ℝ) * (2/3 : ℝ) ^ 6668 := by rfl
-- @@inst_D7
example := statement 0 (by unfold Dom; norm_num)
-- @@key_D7
example : answer 0 = (1/4 : ℝ) * (2/3 : ℝ) ^ 0 := by rfl
-- @@inst_D8
example := statement 100000 (by unfold Dom; norm_num)
-- @@key_D8
example : answer 100000 = (1/4 : ℝ) * (2/3 : ℝ) ^ 100000 := by rfl

-- @@nonvac
/-- The only hypothesis of `statement` is `Dom c`; witness `c = 2021`. -/
theorem nonvacuity : ∃ c : ℕ, Dom c := ⟨2021, by unfold Dom; norm_num⟩

end PA
