import Mathlib

namespace PA

-- @@core
/-- `isCos = true`: objective cos(3x), constraint cos x, maximize;
    `isCos = false`: objective sin(3x), constraint sin x, minimize. -/
noncomputable def obj (isCos : Bool) (t : ℝ) : ℝ :=
  if isCos then Real.cos (3 * t) else Real.sin (3 * t)

noncomputable def con (isCos : Bool) (t : ℝ) : ℝ :=
  if isCos then Real.cos t else Real.sin t

/-- Achievable values of the objective sum under the constraint. -/
def S (isCos : Bool) : Set ℝ :=
  {s | ∃ x : Fin 10 → ℝ, (∑ i, con isCos (x i)) = 0 ∧ s = ∑ i, obj isCos (x i)}

noncomputable abbrev answer (isCos : Bool) : ℝ :=
  if isCos then 480 / 49 else -480 / 49

def Dom (_isCos : Bool) : Prop := True

theorem statement (isCos : Bool) (h : Dom isCos) :
    if isCos then IsGreatest (S isCos) (answer isCos)
    else IsLeast (S isCos) (answer isCos) := by sorry

-- @@inst_R1
example := statement false (by trivial)
-- @@key_R1
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_R2
example := statement false (by trivial)
-- @@key_R2
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_D1
example := statement false (by trivial)
-- @@key_D1
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_D2
example := statement false (by trivial)
-- @@key_D2
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_D3
example := statement false (by trivial)
-- @@key_D3
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_D4
example := statement false (by trivial)
-- @@key_D4
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_D5
example := statement false (by trivial)
-- @@key_D5
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_D6
example := statement false (by trivial)
-- @@key_D6
example : answer false = -480 / 49 := by norm_num [answer]
-- @@inst_D7
example := statement false (by trivial)
-- @@key_D7
example : answer false = -480 / 49 := by norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ isCos : Bool, Dom isCos := ⟨true, trivial⟩

end PA
