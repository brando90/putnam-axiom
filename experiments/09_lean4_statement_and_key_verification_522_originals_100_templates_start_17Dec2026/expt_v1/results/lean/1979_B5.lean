import Mathlib

open Set MeasureTheory

namespace PA

-- @@core
-- Read "maximum" as the sharp upper bound (supremum); it is not attained.
noncomputable abbrev answer : ENNReal := 4

def quadrant (sx sy : Bool) : Set (ℝ × ℝ) :=
  {p | (if sx then 0 < p.1 else p.1 < 0) ∧
       (if sy then 0 < p.2 else p.2 < 0)}

def admissible (C : Set (ℝ × ℝ)) : Prop :=
  IsClosed C ∧ Convex ℝ C ∧ (0, 0) ∈ C ∧
    (∀ m n : ℤ, ((m : ℝ), (n : ℝ)) ∈ C → m = 0 ∧ n = 0) ∧
    (∀ sx sy : Bool, volume (C ∩ quadrant sx sy) = volume C / 4)

theorem statement :
    IsLUB
      {a : ENNReal | ∃ C : Set (ℝ × ℝ), admissible C ∧ volume C = a}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ C : Set (ℝ × ℝ), admissible C := by
  refine ⟨{(0, 0)}, isClosed_singleton, convex_singleton _, by simp, ?_, ?_⟩
  · intro m n h
    simp only [Set.mem_singleton_iff, Prod.mk.injEq] at h
    exact ⟨by exact_mod_cast h.1, by exact_mod_cast h.2⟩
  · intro sx sy
    have h0 : volume ({(0, 0)} : Set (ℝ × ℝ)) = 0 := measure_singleton _
    have hq : volume (({(0, 0)} : Set (ℝ × ℝ)) ∩ quadrant sx sy) = 0 :=
      measure_mono_null Set.inter_subset_left h0
    rw [hq, h0]
    simp

end PA
