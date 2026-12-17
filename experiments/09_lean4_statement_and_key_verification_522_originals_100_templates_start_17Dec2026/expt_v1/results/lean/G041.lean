import Mathlib

namespace PA

-- @@core
/-- Non-attainable scores for point values `a`, `b`: non-negative integers not of the form a*x + b*y with x, y ≥ 0. -/
def nonAttainable (a b : ℕ) : Set ℕ := {n : ℕ | ¬ ∃ x y : ℕ, a * x + b * y = n}

/-- All template parameters are variable letters (rename-only), so the domain is trivial. -/
def Dom : Prop := True

noncomputable abbrev answer : ℕ := 19

theorem statement (h : Dom) :
    {s : ℕ | ∃ a b : ℕ, 0 < b ∧ b < a ∧ (nonAttainable a b).ncard = 35 ∧
      (nonAttainable a b).Finite ∧ 58 ∈ nonAttainable a b ∧ s = a + b} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b : ℕ, 0 < b ∧ b < a ∧ (nonAttainable a b).ncard = 35 ∧
    (nonAttainable a b).Finite ∧ 58 ∈ nonAttainable a b := by
  have key : nonAttainable 11 8 =
      ↑((Finset.range 70).filter (fun n => ∀ x < 8, ∀ y < 12, 11 * x + 8 * y ≠ n)) := by
    ext n
    simp only [nonAttainable, Set.mem_setOf_eq, Finset.coe_filter, Finset.mem_range]
    constructor
    · intro hn
      by_cases h70 : n < 70
      · exact ⟨h70, fun x _ y _ hxy => hn ⟨x, y, hxy⟩⟩
      · exact absurd ⟨(3 * n) % 8, (n - 11 * ((3 * n) % 8)) / 8, by omega⟩ hn
    · rintro ⟨h70, hall⟩ ⟨x, y, hxy⟩
      exact hall x (by omega) y (by omega) hxy
  refine ⟨11, 8, by norm_num, by norm_num, ?_, ?_, ?_⟩
  · rw [key, Set.ncard_coe_finset]; decide
  · rw [key]; exact Finset.finite_toSet _
  · rw [key]; simp only [Finset.coe_filter, Finset.mem_range, Set.mem_setOf_eq]; decide

end PA
