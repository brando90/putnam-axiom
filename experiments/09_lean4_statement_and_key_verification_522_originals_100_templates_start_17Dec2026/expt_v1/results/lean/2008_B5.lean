import Mathlib

namespace PA
-- @@core
noncomputable abbrev answer : ℝ := 10

def admissible (f : ℝ → ℝ) : Prop :=
  ContDiff ℝ 1 f ∧ f 0 = 5 ∧
    ∀ q : ℚ, ∃ r : ℚ, f (q : ℝ) = (r : ℝ) ∧ r.den = q.den

theorem statement :
    (∀ f : ℝ → ℝ, admissible f ↔
      f = (fun x => x + 5) ∨ f = (fun x => 5 - x)) ∧
    {f : ℝ → ℝ | admissible f}.Finite ∧
    (∀ x : ℝ, (∑ᶠ f : {f : ℝ → ℝ // admissible f}, f.val x) = answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ f : ℝ → ℝ, admissible f := by
  refine ⟨fun x => x + 5, contDiff_id.add contDiff_const, by norm_num, ?_⟩
  intro q
  refine ⟨q + 5, by push_cast; rfl, ?_⟩
  apply Nat.dvd_antisymm
  · have h := Rat.add_den_dvd q 5
    norm_num at h ⊢
    exact h
  · have h := Rat.add_den_dvd (q + 5) (-5)
    norm_num at h
    simpa using h

end PA
