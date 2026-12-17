import Mathlib

namespace PA

-- @@core
abbrev Dom (bound : ℤ) : Prop :=
  1 ≤ bound ∧ bound ≤ 100

noncomputable abbrev answer (bound : ℤ) : ℝ :=
  4 * (bound : ℝ)

theorem statement (bound : ℤ) (h : Dom bound) :
    IsLeast
      {M : ℝ | ∀ a b c : ℝ,
        let f : ℝ → ℝ := fun x => a * x ^ 2 + b * x + c;
        (∀ x : ℝ, |x| ≤ 1 → |f x| ≤ (bound : ℝ)) →
        ∀ x : ℝ, |x| ≤ 1 → |deriv f x| ≤ M}
      (answer bound) := by
  sorry

-- @@inst_R1
example := statement 10 (by norm_num [Dom])

-- @@key_R1
example : answer 10 = 40 := by norm_num [answer]

-- @@inst_R2
example := statement 22 (by norm_num [Dom])

-- @@key_R2
example : answer 22 = 88 := by norm_num [answer]

-- @@inst_R3
example := statement 32 (by norm_num [Dom])

-- @@key_R3
example : answer 32 = 128 := by norm_num [answer]

-- @@inst_R4
example := statement 49 (by norm_num [Dom])

-- @@key_R4
example : answer 49 = 196 := by norm_num [answer]

-- @@inst_R5
example := statement 89 (by norm_num [Dom])

-- @@key_R5
example : answer 89 = 356 := by norm_num [answer]

-- @@inst_D1
example := statement 48 (by norm_num [Dom])

-- @@key_D1
example : answer 48 = 192 := by norm_num [answer]

-- @@inst_D2
example := statement 84 (by norm_num [Dom])

-- @@key_D2
example : answer 84 = 336 := by norm_num [answer]

-- @@inst_D3
example := statement 33 (by norm_num [Dom])

-- @@key_D3
example : answer 33 = 132 := by norm_num [answer]

-- @@inst_D4
example := statement 50 (by norm_num [Dom])

-- @@key_D4
example : answer 50 = 200 := by norm_num [answer]

-- @@inst_D5
example := statement 31 (by norm_num [Dom])

-- @@key_D5
example : answer 31 = 124 := by norm_num [answer]

-- @@inst_D6
example := statement 81 (by norm_num [Dom])

-- @@key_D6
example : answer 81 = 324 := by norm_num [answer]

-- @@inst_D7
example := statement 1 (by norm_num [Dom])

-- @@key_D7
example : answer 1 = 4 := by norm_num [answer]

-- @@inst_D8
example := statement 100 (by norm_num [Dom])

-- @@key_D8
example : answer 100 = 400 := by norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ bound : ℤ, Dom bound :=
  ⟨1, by norm_num [Dom]⟩

theorem inner_nonvacuity :
    ∃ (bound : ℤ) (a b c x : ℝ),
      Dom bound ∧
      (∀ t : ℝ, |t| ≤ 1 → |a * t ^ 2 + b * t + c| ≤ (bound : ℝ)) ∧
      |x| ≤ 1 := by
  refine ⟨1, 0, 0, 0, 0, by norm_num [Dom], ?_, ?_⟩
  · intro t _
    have h0 : (0 : ℝ) * t ^ 2 + 0 * t + 0 = 0 := by ring
    rw [h0, abs_zero]
    norm_num
  · rw [abs_zero]
    norm_num

end PA
