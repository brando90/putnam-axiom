import Mathlib
open Set
namespace PA
-- @@core
/-- Left endpoint of the subinterval of (0,1) cut by `P 0, …, P (n-1)` that contains `P n`. -/
noncomputable def leftEnd (P : ℕ → ℝ) (n : ℕ) : ℝ :=
  sSup (insert 0 (P '' {i | i < n ∧ P i < P n}))
/-- Right endpoint of that subinterval. -/
noncomputable def rightEnd (P : ℕ → ℝ) (n : ℕ) : ℝ :=
  sInf (insert 1 (P '' {i | i < n ∧ P n < P i}))
noncomputable def a (P : ℕ → ℝ) (n : ℕ) : ℝ := P n - leftEnd P n
noncomputable def b (P : ℕ → ℝ) (n : ℕ) : ℝ := rightEnd P n - P n

noncomputable abbrev answer : ℝ := 1 / 3

theorem statement (P : ℕ → ℝ) (hinj : Function.Injective P)
    (hmem : ∀ n, P n ∈ Ioo (0:ℝ) 1)
    (hdense : ∀ x y : ℝ, 0 ≤ x → x < y → y ≤ 1 → ∃ n, P n ∈ Ioo x y) :
    HasSum (fun n => a P n * b P n * (a P n + b P n)) answer := by sorry
-- @@nonvac
theorem nonvacuity : ∃ P : ℕ → ℝ, Function.Injective P ∧ (∀ n, P n ∈ Ioo (0:ℝ) 1) ∧
    (∀ x y : ℝ, 0 ≤ x → x < y → y ≤ 1 → ∃ n, P n ∈ Ioo x y) := by
  haveI : Infinite (Ioo (0:ℚ) 1) := (Set.Ioo_infinite (by norm_num : (0:ℚ) < 1)).to_subtype
  obtain ⟨d⟩ := nonempty_denumerable (Ioo (0:ℚ) 1)
  let e : ℕ ≃ Ioo (0:ℚ) 1 := (Denumerable.eqv (Ioo (0:ℚ) 1)).symm
  refine ⟨fun n => ((e n : ℚ) : ℝ), ?_, ?_, ?_⟩
  · intro m n h
    have h1 : ((e m : ℚ)) = (e n : ℚ) := by
      have h' : ((e m : ℚ) : ℝ) = ((e n : ℚ) : ℝ) := h
      exact_mod_cast h'
    exact e.injective (Subtype.ext h1)
  · intro n
    have h := (e n).2
    show ((e n : ℚ) : ℝ) ∈ Ioo (0:ℝ) 1
    constructor
    · exact_mod_cast h.1
    · exact_mod_cast h.2
  · intro x y hx hxy hy
    obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn hxy
    have hq0 : (0:ℚ) < q := by exact_mod_cast (lt_of_le_of_lt hx hq1)
    have hq1' : q < (1:ℚ) := by exact_mod_cast (lt_of_lt_of_le hq2 hy)
    refine ⟨e.symm ⟨q, hq0, hq1'⟩, ?_⟩
    simp only [Equiv.apply_symm_apply]
    exact ⟨hq1, hq2⟩
end PA
