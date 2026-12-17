import Mathlib

namespace PA

-- @@core
/-- The functional equation of the problem. -/
def FE (f : ℝ → ℝ) : Prop := ∀ x y : ℝ, f (Real.sqrt (x ^ 2 + y ^ 2)) = f x * f y

/-- Key: f(x) = f(i)^((x/i)^2); `c` stands for f(i). -/
noncomputable abbrev answer (i : ℕ) (c x : ℝ) : ℝ := c ^ ((x / (i : ℝ)) ^ 2)

def Dom (i : ℕ) : Prop := 1 ≤ i ∧ i ≤ 100

theorem statement (i : ℕ) (h : Dom i) :
    ∀ f : ℝ → ℝ, Continuous f → FE f →
      (f = 0 ∨ ∀ x : ℝ, f x = answer i (f i) x) := by sorry

-- @@inst_R1
example := statement 15 (by norm_num [Dom])
-- @@key_R1
example : ∀ c x : ℝ, answer 15 c x = c ^ ((x / 15) ^ 2) := by intro c x; norm_num [answer]
-- @@inst_R2
example := statement 21 (by norm_num [Dom])
-- @@key_R2
example : ∀ c x : ℝ, answer 21 c x = c ^ ((x / 21) ^ 2) := by intro c x; norm_num [answer]
-- @@inst_R3
example := statement 55 (by norm_num [Dom])
-- @@key_R3
example : ∀ c x : ℝ, answer 55 c x = c ^ ((x / 55) ^ 2) := by intro c x; norm_num [answer]
-- @@inst_R4
example := statement 50 (by norm_num [Dom])
-- @@key_R4
example : ∀ c x : ℝ, answer 50 c x = c ^ ((x / 50) ^ 2) := by intro c x; norm_num [answer]
-- @@inst_R5
example := statement 60 (by norm_num [Dom])
-- @@key_R5
example : ∀ c x : ℝ, answer 60 c x = c ^ ((x / 60) ^ 2) := by intro c x; norm_num [answer]
-- @@inst_D1
example := statement 25 (by norm_num [Dom])
-- @@key_D1
example : ∀ c h : ℝ, answer 25 c h = c ^ ((h / 25) ^ 2) := by intro c h; norm_num [answer]
-- @@inst_D2
example := statement 13 (by norm_num [Dom])
-- @@key_D2
example : ∀ c w : ℝ, answer 13 c w = c ^ ((w / 13) ^ 2) := by intro c w; norm_num [answer]
-- @@inst_D3
example := statement 40 (by norm_num [Dom])
-- @@key_D3
example : ∀ c v : ℝ, answer 40 c v = c ^ ((v / 40) ^ 2) := by intro c v; norm_num [answer]
-- @@inst_D4
example := statement 24 (by norm_num [Dom])
-- @@key_D4
example : ∀ c t : ℝ, answer 24 c t = c ^ ((t / 24) ^ 2) := by intro c t; norm_num [answer]
-- @@inst_D5
example := statement 45 (by norm_num [Dom])
-- @@key_D5
example : ∀ c d : ℝ, answer 45 c d = c ^ ((d / 45) ^ 2) := by intro c d; norm_num [answer]
-- @@inst_D6
example := statement 30 (by norm_num [Dom])
-- @@key_D6
example : ∀ c s : ℝ, answer 30 c s = c ^ ((s / 30) ^ 2) := by intro c s; norm_num [answer]
-- @@inst_D7
example := statement 1 (by norm_num [Dom])
-- @@key_D7
-- Stored key f(1)^{z} (the generator drops the square when i = 1). This check is expected to FAIL
-- (it leaves the goal c ^ z ^ 2 = c ^ z): e.g. c = 2, z = 2 gives 2^4 = 16 ≠ 4 = 2^2.
example : ∀ c z : ℝ, answer 1 c z = c ^ z := by intro c z; norm_num [answer]
-- @@inst_D8
example := statement 100 (by norm_num [Dom])
-- @@key_D8
example : ∀ c x : ℝ, answer 100 c x = c ^ ((x / 100) ^ 2) := by intro c x; norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ i : ℕ, Dom i ∧ ∃ f : ℝ → ℝ, Continuous f ∧ FE f ∧ f ≠ 0 := by
  refine ⟨1, by norm_num [Dom], fun _ => 1, continuous_const, ?_, ?_⟩
  · intro x y; simp
  · intro h; have := congrFun h 0; simp at this

end PA
