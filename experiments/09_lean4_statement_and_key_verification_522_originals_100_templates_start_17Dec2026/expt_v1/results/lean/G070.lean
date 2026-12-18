import Mathlib
open MeasureTheory

namespace PA

-- @@core
/-- Generator key: `val = ⌊(k+1)/2⌋`, key `log (val^2 / k)`. This is the closed form in the
generator's solution text. For even `k` it is NOT the true maximum, which is
`log ((k+1)^2 / (4k))`. -/
noncomputable abbrev answer (k : ℕ) : ℝ :=
  Real.log ((((k + 1) / 2 : ℕ) : ℝ) ^ 2 / (k : ℝ))

/-- Generator domain: `RandomInt(1, 100000)` with `assert k > 1`. -/
def Dom (k : ℕ) : Prop := 2 ≤ k ∧ k ≤ 100000

/-- Achievable values of `∫_1^k f(x)/x dx` over integrable `f` on `[1,k]`
with `-1 ≤ f ≤ 1` and `∫_1^k f = 0`. -/
def Achievable (k : ℕ) : Set ℝ :=
  {s | ∃ f : ℝ → ℝ, IntervalIntegrable f volume 1 (k : ℝ) ∧
      (∀ x ∈ Set.Icc (1 : ℝ) k, -1 ≤ f x ∧ f x ≤ 1) ∧
      (∫ x in (1 : ℝ)..(k : ℝ), f x) = 0 ∧
      s = ∫ x in (1 : ℝ)..(k : ℝ), f x / x}

theorem statement (k : ℕ) (h : Dom k) : IsGreatest (Achievable k) (answer k) := by
  sorry

-- @@inst_R1
example := statement 11960 (by norm_num [Dom])
-- @@key_R1
example : answer 11960 = Real.log (143065521 / 47840) := by
  norm_num [answer]
-- @@inst_R2
example := statement 53524 (by norm_num [Dom])
-- @@key_R2
example : answer 53524 = Real.log (2864925625 / 214096) := by
  norm_num [answer]
-- @@inst_R3
example := statement 87836 (by norm_num [Dom])
-- @@key_R3
example : answer 87836 = Real.log (7715338569 / 351344) := by
  norm_num [answer]
-- @@inst_R4
example := statement 43229 (by norm_num [Dom])
-- @@key_R4
example : answer 43229 = Real.log (467208225 / 43229) := by
  norm_num [answer]
-- @@inst_R5
example := statement 64943 (by norm_num [Dom])
-- @@key_R5
example : answer 64943 = Real.log (1054430784 / 64943) := by
  norm_num [answer]
-- @@inst_D1
example := statement 7650 (by norm_num [Dom])
-- @@key_D1
example : answer 7650 = Real.log (14630625 / 7650) := by
  norm_num [answer]
-- @@inst_D2
example := statement 50327 (by norm_num [Dom])
-- @@key_D2
example : answer 50327 = Real.log (633226896 / 50327) := by
  norm_num [answer]
-- @@inst_D3
example := statement 18304 (by norm_num [Dom])
-- @@key_D3
example : answer 18304 = Real.log (83759104 / 18304) := by
  norm_num [answer]
-- @@inst_D4
example := statement 97913 (by norm_num [Dom])
-- @@key_D4
example : answer 97913 = Real.log (2396787849 / 97913) := by
  norm_num [answer]
-- @@inst_D5
example := statement 79775 (by norm_num [Dom])
-- @@key_D5
example : answer 79775 = Real.log (1591052544 / 79775) := by
  norm_num [answer]
-- @@inst_D6
example := statement 81638 (by norm_num [Dom])
-- @@key_D6
example : answer 81638 = Real.log (1666190761 / 81638) := by
  norm_num [answer]
-- @@inst_D8
example := statement 100000 (by norm_num [Dom])
-- @@key_D8
example : answer 100000 = Real.log (2500000000 / 100000) := by
  norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ k : ℕ, Dom k ∧ (Achievable k).Nonempty :=
  ⟨3, by norm_num [Dom], 0, fun _ => 0, intervalIntegrable_const,
    fun x _ => by norm_num, by simp, by simp⟩

end PA
